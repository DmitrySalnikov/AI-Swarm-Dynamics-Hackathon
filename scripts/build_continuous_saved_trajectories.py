"""Window complete own streams without using phase labels or phase boundaries."""
import argparse
import csv
import hashlib
import json
import math
from pathlib import Path
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from tokenizers import Tokenizer
from swarm_pipeline.analyze import embed, vector_key
from swarm_pipeline.supervision import read_json,write_json
from swarm_pipeline.uniform_windows import segment,snapshot_rows,compute

SOURCE=Path('artifacts/pipeline-ladder-v2-simple')
OUT=Path('artifacts/pipeline-joined-trajectories/continuous')
WIDTHS=(400,2048,4096)
SEEDS={1:3,2:82,3:83,4:84}


def own_streams(directory, channel):
    """Append only returned own output in call order; no phase-dependent cuts."""
    state=read_json(directory/'state.json')
    assert state['status']=='completed' and state['pending'] is None
    pieces={int(i):[] for i in state['agents']}
    provenance=[]
    fields=('reasoning',) if channel=='reasoning' else ('reasoning','content')
    for p in sorted(directory.glob('calls/*/request.json')):
        q=read_json(p);r=read_json(p.with_name('response.json'))
        aid=int(q['agent'])
        pieces[aid].extend(r[field] for field in fields if r.get(field))
        provenance.append({'call':q['call'],'agent':aid,
            'response_sha256':hashlib.sha256(p.with_name('response.json').read_bytes()).hexdigest()})
    return {aid:'\n\n'.join(parts) for aid,parts in pieces.items()},provenance


def draw(rows, channel, width):
    fig,axes=plt.subplots(4,4,figsize=(16,10),sharex='col',sharey='row')
    metrics=(('R','Mean vector length R'),('pair_cosine','Mean pairwise cosine'),
             ('eff_dim','Effective dimension'),('n_active','Active authors'))
    for col,level in enumerate(range(1,5)):
        for condition,color,label in (('swarm','#2476d2','Swarm'),('private','#e57532','Private')):
            selected=[r for r in rows if r['level']==level and r['channel']==channel and r['width']==width and r['condition']==condition]
            finite=[r for r in selected if math.isfinite(r['R'])]
            for row,(key,_) in enumerate(metrics):
                data=selected if key=='n_active' else finite
                axes[row,col].plot([r['x']/1000 for r in data],[r[key] for r in data],
                                  color=color,label=label,lw=1.6,marker='o',ms=2.5)
                if key!='n_active':
                    prefix=[r for r in finite if r['n_active']==10]
                    axes[row,col].plot([r['x']/1000 for r in prefix],[r[key] for r in prefix],color=color,lw=3)
        axes[0,col].set_title(f'Level {level}')
        axes[-1,col].set_xlabel('Cumulative own generated tokens (thousands)')
        for ax in axes[:,col]:
            ax.grid(alpha=.2);ax.set_axisbelow(True)
        axes[0,col].set_ylim(0,1.02)
        axes[1,col].set_ylim(0,1.02)
        axes[2,col].set_ylim(bottom=0)
        axes[3,col].set_ylim(0,11)
    for row,(_,label) in enumerate(metrics):axes[row,0].set_ylabel(label)
    axes[0,0].legend(loc='lower left')
    title='Reasoning only' if channel=='reasoning' else 'Reasoning + visible own output'
    fig.suptitle(f'Continuous own streams: {title} | W={width}, stride={width//2}',fontsize=14)
    fig.text(.5,.015,'One unbroken token clock per author; windows cross transitions. Thick prefix: N=10; thin: 4≤N<10. No padding, held vectors or interpolated samples; not wall time.',ha='center',fontsize=9)
    fig.tight_layout(rect=(0,.04,1,.96))
    fig.savefig(OUT/f'{channel}_w{width}.png',dpi=150)
    plt.close(fig)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--embed',action='store_true',help='Embed uncached saved-text windows; never generates agent text')
    args=parser.parse_args()
    OUT.mkdir(parents=True,exist_ok=True)
    tokenizer=Tokenizer.from_file('artifacts/pipeline-analysis/deepseek-tokenizer.json')
    plans=[];texts=[];sources=[]
    for level,seed in SEEDS.items():
        for channel in ('reasoning','all_output'):
            for condition,folder in (('swarm','swarm/cooperative'),('private','private/fixed')):
                directory=SOURCE/f'rung_{level}'/folder/f'seed_{seed}'
                streams,provenance=own_streams(directory,channel)
                layout={aid:[segment(text,0,tokenizer)] for aid,text in streams.items()}
                lengths={aid:parts[0]['end'] for aid,parts in layout.items()}
                sources.append({'level':level,'condition':condition,'channel':channel,'directory':str(directory),
                                'lengths':lengths,'calls':provenance})
                for width in WIDTHS:
                    starts=list(range(0,max(0,max(lengths.values())-width+1),width//2))
                    rows=snapshot_rows(layout,starts,width,condition)
                    texts.extend(text for r in rows if len(r['windows'])>=4 for text in r['windows'].values())
                    # Low-count tails remain represented by N but do not need embeddings.
                    plans.append((level,channel,width,rows))
    unique={vector_key(t):t for t in texts}
    cache=OUT/'embedding-cache';cache.mkdir(exist_ok=True)
    # Reuse available exact content hashes before requesting any new vectors.
    candidates=[Path('artifacts/pipeline-analysis/embedding-cache'),Path('artifacts/pipeline-windows/embedding-cache')]
    for key in unique:
        target=cache/f'{key}.npy'
        if target.exists():continue
        for candidate in candidates:
            source=candidate/target.name
            if source.exists():
                target.write_bytes(source.read_bytes());break
    missing=[text for key,text in unique.items() if not (cache/f'{key}.npy').exists()]
    plan={'source':str(SOURCE),'sources':sources,'widths':WIDTHS,'unique_windows':len(unique),
          'uncached_windows':len(missing),'uncached_characters':sum(map(len,missing)),
          'estimated_usd_at_0_02_per_million_tokens':sum(len(t)/2*.02/1e6 for t in missing),
          'generation_calls':0,'phase_labels_used_in_window_construction':False}
    write_json(OUT/'plan.json',plan)
    print(json.dumps({k:v for k,v in plan.items() if k!='sources'}),flush=True)
    if missing and not args.embed:return
    vectors=embed(list(unique.values()),OUT,workers=16,cache_dir=cache)
    output=[]
    for level,channel,width,rows in plans:
        active=[r for r in rows if len(r['windows'])>=4]
        computed=compute(active,vectors)
        for r in computed:r.update(level=level,channel=channel,width=width)
        output.extend(computed)
        # Keep N<4 tails in CSV rather than pretending geometry remains estimable.
        for r in rows:
            if len(r['windows'])<4:
                output.append({'condition':r['condition'],'start':r['start'],'x':r['x'],
                    'n_active':len(r['windows']),'agents':','.join(map(str,sorted(r['windows']))),
                    'R':float('nan'),'eff_dim':float('nan'),'pair_cosine':float('nan'),
                    'matched_drift':float('nan'),'n_matched':0,'level':level,'channel':channel,'width':width})
    with (OUT/'trajectories.csv').open('w',encoding='utf-8',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=list(output[0]));writer.writeheader();writer.writerows(output)
    for channel in ('reasoning','all_output'):
        for width in WIDTHS:draw(output,channel,width)
    write_json(OUT/'status.json',{'state':'complete','rows':len(output),'generation_calls':0,
        'embedding_receipt_usd':sum((read_json(p).get('usage') or {}).get('cost',0) for p in (OUT/'embedding-requests').glob('*.response.json'))})


if __name__=='__main__':main()
