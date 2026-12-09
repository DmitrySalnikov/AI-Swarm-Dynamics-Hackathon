"""Audit saved multi-model distribution runs and draw length comparisons offline."""
import argparse
from collections import Counter
import csv
import json
from pathlib import Path
import statistics as stats
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from tokenizers import Tokenizer
from swarm_pipeline.analyze import token_data
from swarm_pipeline.phase_windows import load_channels, parse_action
from swarm_pipeline.protocol_v2 import STEP_INSTRUCTIONS
from swarm_pipeline.supervision import read_json, write_json

LABELS={'deepseek-pro':'DeepSeek Pro','glm':'GLM-5.3','kimi':'Kimi-K2.6'}
COLORS={'deepseek-pro':'#347bc6','glm':'#31966c','kimi':'#b56cc4'}


def draw_separate_models(authors, root):
    """Use linear scales within each model; show all four groups per level."""
    for key,label in LABELS.items():
        fig,axes=plt.subplots(2,4,figsize=(15,6.5),sharey='row')
        for col,level in enumerate(range(1,5)):
            for repeat in range(1,5):
                selected=[a for a in authors if a['model_key']==key and a['level']==level and a['repeat']==repeat]
                if not selected:continue
                x=repeat+np.linspace(-.14,.14,len(selected))
                for row,field,color in ((0,'reasoning_tokens_common',COLORS[key]),(1,'chat_tokens_common','#e38a3b')):
                    values=[a[field] for a in selected]
                    axes[row,col].scatter(x,values,s=27,color=color,alpha=.8)
                    axes[row,col].hlines(stats.median(values),repeat-.23,repeat+.23,color='black',lw=2)
            axes[0,col].set_title(f'Level {level}')
            for ax in axes[:,col]:
                ax.set_xticks(range(1,5),['Group 1','Group 2','Group 3','Group 4'],rotation=15)
                ax.set_ylim(bottom=0)
                ax.set_axisbelow(True);ax.grid(axis='y',alpha=.2)
        axes[0,0].set_ylabel('Observed reasoning tokens\n(common tokenizer; linear scale)')
        axes[1,0].set_ylabel('Published preference tokens\n(common tokenizer; linear scale)')
        fig.suptitle(f'{label}: distribution only | four groups of ten per level',fontsize=14)
        fig.text(.5,.015,'Each dot = one agent; black bar = group median. Recovery fragments retained. Scales differ between model figures.',ha='center',fontsize=9)
        fig.tight_layout(rect=(0,.04,1,.95))
        fig.savefig(root/f'distribution-{key}-linear.png',dpi=155)
        plt.close(fig)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root',type=Path,default=Path('artifacts/pipeline-model-distribution'))
    args=parser.parse_args()
    root=args.root
    records=read_json(root/'results.json')
    tokenizer=Tokenizer.from_file('artifacts/pipeline-analysis/deepseek-tokenizer.json')
    authors,groups,calls=[],[],[]
    for record in records:
        directory=Path(record['directory'])
        manifest=read_json(directory/'manifest.json')
        state=read_json(directory/'state.json')
        identity={k:record[k] for k in ('model_key','level','repeat','seed')}
        group={**identity,'status':record['status'],'directory':str(directory)}
        own_calls=[]
        for path in sorted(directory.glob('calls/*/request.json')):
            q=read_json(path)
            assert q['context']['phase']=='negotiation'
            step='claim' if q['context']['negotiated'] else 'send'
            assert q['context']['instruction']==STEP_INSTRUCTIONS[step]
            assert {t['id']:t['prompt'] for t in q['context']['tasks']}=={t['id']:t['prompt'] for t in manifest['tasks']}
            if not path.with_name('response.json').exists():
                continue
            r=read_json(path.with_name('response.json'))
            event=read_json(path.with_name('event.json')) if path.with_name('event.json').exists() else {}
            reasoning=(r.get('reasoning') or '')
            usage=r.get('usage') or {}
            timing=r.get('stream_diagnostics') or {}
            first,last=timing.get('first_chunk_at'),timing.get('last_chunk_at')
            row={**identity,'agent':q['agent'],'call':q['call'],'step':step,
                 'finish_reason':r.get('finish_reason'),'error':event.get('action_error'),
                 'native_reasoning_tokens':(usage.get('completion_tokens_details') or {}).get('reasoning_tokens'),
                 'common_reasoning_tokens':len(token_data(tokenizer,reasoning)),
                 'reasoning_characters':len(reasoning),'reasoning_utf8_bytes':len(reasoning.encode()),
                 'stream_seconds':last-first if first is not None and last is not None else None,
                 'max_stream_gap_seconds':timing.get('max_gap_seconds'),
                 'cost_rub':r.get('cost_rub'),'cost_estimated':r.get('cost_estimated'),
                 'actual_model':r.get('actual_model'),'source':str(path.with_name('response.json'))}
            own_calls.append(row);calls.append(row)
        group.update(calls=len(own_calls),interruptions=sum(c['finish_reason']!='stop' for c in own_calls),
            format_errors=sum(bool(c['error']) and c['finish_reason']=='stop' for c in own_calls),
            calls_with_observed_reasoning=sum(c['reasoning_characters']>0 for c in own_calls))
        if record['status']=='completed':
            streams,receipts=load_channels(directory)
            assert state['phase']=='solving' and all(not a['answers'] for a in state['agents'].values())
            assert len({a['order'][0] for a in state['agents'].values()})==10
            accepted=Counter()
            for path in directory.glob('calls/*/event.json'):
                event=read_json(path);response=read_json(path.with_name('response.json'))
                if response['finish_reason']=='stop' and not event.get('action_error'):
                    action=parse_action(response['content'])
                    q=read_json(path.with_name('request.json'))
                    assert action['action']==('claim' if q['context']['negotiated'] else 'send')
                    accepted[action['action']]+=1
            assert accepted=={'send':10,'claim':10}
            group['accepted']=dict(accepted)
            values=[]
            for agent in range(1,11):
                text=streams[('negotiation','reasoning')][agent]
                native=[c['native_reasoning_tokens'] for c in own_calls if c['agent']==agent]
                row={**identity,'agent':agent,'reasoning_tokens_common':len(token_data(tokenizer,text)),
                    'chat_tokens_common':len(token_data(tokenizer,streams[('negotiation','payload')][agent])),
                    'reasoning_characters':len(text),'reasoning_utf8_bytes':len(text.encode()),
                    'native_reasoning_tokens':sum(native) if native and all(v is not None for v in native) else None}
                authors.append(row);values.append(row['reasoning_tokens_common'])
            group.update(median_reasoning=stats.median(values),max_reasoning=max(values),min_reasoning=min(values),
                         cv_reasoning=stats.pstdev(values)/stats.mean(values) if stats.mean(values)>0 else None)
        groups.append(group)
    for name,rows in [('authors',authors),('calls',calls)]:
        if rows:
            with (root/f'{name}.csv').open('w',encoding='utf-8',newline='') as f:
                writer=csv.DictWriter(f,fieldnames=list(rows[0]));writer.writeheader();writer.writerows(rows)
    budget=read_json(root/'shared-budget.json')
    write_json(root/'summary.json',{'groups':groups,'groups_attempted':len(records),'groups_successful':sum(g['status']=='completed' for g in groups),
        'budget':{k:v for k,v in budget.items() if k!='receipts'},
        'measurement':'Observed text counted with one saved DeepSeek tokenizer; not native token equality across models.',
        'limitations':['Missing reasoning is not zero internal computation','One agent is not an independent group replicate',
                      'Concurrent shared service load prevents treating this as a controlled speed benchmark',
                      'No solves or embeddings; no cooperation-geometry conclusion']})
    fig,axes=plt.subplots(2,4,figsize=(16,7),sharey='row')
    for col,level in enumerate(range(1,5)):
        for x,(key,label) in enumerate(LABELS.items()):
            for repeat in range(1,5):
                selected=[a for a in authors if a['model_key']==key and a['level']==level and a['repeat']==repeat]
                if not selected:
                    continue
                xx=x+(repeat-2.5)*.15+np.linspace(-.04,.04,len(selected))
                for row,field in ((0,'reasoning_tokens_common'),(1,'chat_tokens_common')):
                    values=[a[field] for a in selected]
                    axes[row,col].scatter(xx,values,s=21,alpha=.75,color=COLORS[key])
                    axes[row,col].hlines(stats.median(values),x+(repeat-2.5)*.15-.055,
                                        x+(repeat-2.5)*.15+.055,color='black',lw=1.6)
        axes[0,col].set_title(f'Level {level}')
        for row in (0,1):
            axes[row,col].set_xticks(range(3),list(LABELS.values()),rotation=18)
            axes[row,col].set_axisbelow(True);axes[row,col].grid(axis='y',alpha=.2)
    axes[0,0].set_yscale('symlog',linthresh=100)
    axes[0,0].set_ylim(bottom=0)
    axes[0,0].set_ylabel('Observed reasoning: common tokenizer\n(symmetric log above 100 tokens)')
    axes[1,0].set_ylabel('Published preference: common tokenizer')
    axes[1,0].set_ylim(bottom=0)
    fig.suptitle('Distribution only: three models, four groups of ten per level',fontsize=14)
    fig.text(.5,.015,'Each dot = one agent; four clusters/model = independent group seeds; black bars = medians. All observed recovery fragments retained.',ha='center',fontsize=9)
    fig.tight_layout(rect=(0,.04,1,.95))
    fig.savefig(root/'distribution-models.png',dpi=160)
    plt.close(fig)
    draw_separate_models(authors,root)
    print(json.dumps({'groups':len(groups),'successful':sum(g['status']=='completed' for g in groups),
        'authors':len(authors),'ledger_rub':budget['charged_or_estimated_rub']},indent=2))


if __name__=='__main__':
    main()
