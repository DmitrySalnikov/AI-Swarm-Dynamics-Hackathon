"""Compare three models on distribution only, with a shared admission budget."""
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import replace
import argparse
import json
import os
from pathlib import Path
import sys
import threading
import time

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from swarm_pipeline.runner import Config
from swarm_pipeline.stable_live import RetainingClient
from swarm_pipeline.supervision import read_json, write_json
from swarm_pipeline.window_pilot import DistributionRunner

MODELS = {'deepseek-pro':'deepseek-ai/DeepSeek-V4-Pro',
          'glm':'zai-org/GLM-5.3', 'kimi':'moonshotai/Kimi-K2.6'}
SEEDS = {1:3, 2:82, 3:83, 4:84}


class SharedBudget:
    """Reserve worst-case exposure for concurrent requests, then settle receipts."""
    def __init__(self, limit, path):
        self.limit, self.path = limit, path
        self.spent, self.pending = 0.0, 0.0
        self.condition = threading.Condition()
        self.receipts = []
        if path.exists():
            raise ValueError('Use a fresh study directory; budget replay requires explicit reconciliation')

    def save(self):
        write_json(self.path, {'limit_rub':self.limit,'charged_or_estimated_rub':self.spent,
            'pending_reservations_rub':self.pending,'receipts':self.receipts})

    def reserve(self, amount):
        with self.condition:
            while self.spent+self.pending+amount > self.limit:
                if not self.pending or self.spent+amount > self.limit:
                    raise RuntimeError('Shared study budget exhausted; request not sent')
                self.condition.wait(timeout=10)
            self.pending += amount
            self.save()

    def settle(self, reserved, amount, record):
        with self.condition:
            self.pending = max(0.0, self.pending-reserved)
            self.spent += amount
            self.receipts.append({**record,'charged_or_estimated_rub':amount})
            self.save()
            self.condition.notify_all()


class StudyClient(RetainingClient):
    def __init__(self, key, budget, cfg, identity, compatibility):
        super().__init__(key)
        self.budget, self.cfg, self.identity = budget, cfg, identity
        self.compatibility = compatibility

    def complete(self, request):
        gate = self.compatibility
        with gate['condition']:
            while gate['state']=='probing':
                gate['condition'].wait(timeout=10)
            if gate['state']=='unsupported':
                raise RuntimeError('Model rejected the shared request schema; no further requests sent')
            probe = gate['state']=='new'
            if probe:
                gate['state']='probing'
        reserved=request['reserved_rub']
        try:
            self.budget.reserve(reserved)
        except Exception:
            if probe:
                with gate['condition']:
                    gate['state']='new'; gate['condition'].notify_all()
            raise
        try:
            response=super().complete(request)
        except BaseException:
            self.budget.settle(reserved,reserved,{**self.identity,'call':request['call'],'unreceipted':True})
            if probe:
                with gate['condition']:
                    gate['state']='new'; gate['condition'].notify_all()
            raise
        usage=response.get('usage')
        valid=isinstance(usage,dict) and all(type(usage.get(k)) is int and usage[k]>=0
                                             for k in ('prompt_tokens','completion_tokens'))
        amount=(usage['prompt_tokens']*self.cfg.price_in+usage['completion_tokens']*self.cfg.price_out
                if valid else reserved)
        self.budget.settle(reserved,amount,{**self.identity,'call':request['call'],
            'finish_reason':response['finish_reason'],'unreceipted':not valid})
        if probe:
            with gate['condition']:
                gate['state']='unsupported' if response.get('http_status') in (400,401,403,404,422) else 'ready'
                gate['condition'].notify_all()
        return response


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',type=Path,default=Path('artifacts/pipeline-model-distribution'))
    parser.add_argument('--total-budget-rub',type=float,default=3000)
    parser.add_argument('--workers',type=int,default=18)
    args=parser.parse_args()
    root=args.out
    root.mkdir(parents=True,exist_ok=True)
    catalogue=read_json(Path('artifacts/pipeline-model-survey/cloudru-catalog.json'))
    metadata={m['id']:m for m in catalogue['data']}
    prices={key:{'input':metadata[name]['metadata']['prompt_tokens_cost']/1e6,
                 'output':metadata[name]['metadata']['generated_tokens_cost']/1e6} for key,name in MODELS.items()}
    budget=SharedBudget(args.total_budget_rub,root/'shared-budget.json')
    gates={k:{'state':'new','condition':threading.Condition()} for k in MODELS}
    plan={'models':MODELS,'repeats':4,'levels':list(SEEDS),'agents':10,'groups':48,
          'scope':'distribution only','prices_rub_per_token':prices,'maximum_total_rub':args.total_budget_rub,
          'created_at':time.time(),'source':'uploaded set_v2 tasks; current unconditional prompts'}
    write_json(root/'plan.json',plan)
    records=[]

    def run_group(key, level, repeat):
        seed=SEEDS[level]+10000+repeat*1000
        baseline=read_json(Path(f'artifacts/pipeline-ladder-v2-simple/rung_{level}/swarm/cooperative/seed_{SEEDS[level]}/manifest.json'))
        cfg=replace(Config(**baseline['config']),model=MODELS[key],seed=seed,max_calls=50,
                    budget_rub=args.total_budget_rub,price_in=prices[key]['input'],price_out=prices[key]['output'])
        identity={'model_key':key,'level':level,'repeat':repeat+1,'seed':seed}
        client=StudyClient(os.environ['CLOUDRU_API_KEY'],budget,cfg,identity,gates[key])
        runner=DistributionRunner(baseline['tasks'],cfg,root/key/f'repeat_{repeat+1}/rung_{level}',
                                  client,workers=10,partial_continuation=True)
        assert runner.manifest['task_hash']==baseline['task_hash']
        try:
            result=runner.run()
            return {**identity,'directory':str(runner.directory),'status':result['status'],
                    'calls':result['calls'],'ledger_rub':result['spent_root_rub']}
        except Exception as exc:
            return {**identity,'directory':str(runner.directory),'status':'failed',
                    'error_type':type(exc).__name__,'error':str(exc)}

    write_json(root/'status.json',{'state':'running','event_key':'model-distribution:running','completed':0,'groups':48})
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        futures=[pool.submit(run_group,key,level,repeat) for repeat in range(4) for level in SEEDS for key in MODELS]
        for future in as_completed(futures):
            records.append(future.result())
            write_json(root/'results.json',records)
            write_json(root/'status.json',{'state':'running','event_key':'model-distribution:running',
                'finished':len(records),'successful':sum(r['status']=='completed' for r in records),'groups':48})
            print(json.dumps(records[-1]),flush=True)
    success=all(r['status']=='completed' for r in records)
    state='complete' if success else 'failed'
    write_json(root/'status.json',{'state':state,'event_key':'model-distribution:'+state,
        'details':{'finished':len(records),'successful':sum(r['status']=='completed' for r in records),
                   'ledger_rub':budget.spent,'results_file':str(root/'results.json')}})
    if not success:
        raise SystemExit(1)


if __name__=='__main__':
    main()
