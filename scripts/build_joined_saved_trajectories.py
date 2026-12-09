"""Join persisted phase-window geometry on a cumulative mean-token axis, offline."""
import csv
import json
import math
from pathlib import Path
import statistics as stats
import sys

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from swarm_pipeline.supervision import read_json,write_json

SOURCE=Path('artifacts/pipeline-ladder-v2-simple')
OUT=Path('artifacts/pipeline-joined-trajectories')
PHASES=('negotiation','solving','exchange')
METRICS=(('R','Mean vector length R'),('pair_cosine','Mean pairwise cosine'),
         ('eff_dim','Effective dimension'),('n_active','Authors per measured point'))


def main():
    OUT.mkdir(parents=True,exist_ok=True)
    coverage=read_json(SOURCE/'figures/phase-analysis/coverage.json')
    rows=[];facts=[]
    for width in (100,200,400):
        for level in range(1,5):
            offsets={};total=0
            for phase in PHASES:
                offsets[phase]=total
                info=next(c for c in coverage if c['rung']==level and c['phase']==phase
                          and c['channel']=='reasoning' and c['condition']=='swarm')
                total+=info['total_tokens']/10
            with (SOURCE/f'figures/phase-analysis/rung_{level}_reasoning_w{width}.csv').open() as f:
                source=list(csv.DictReader(f))
            for condition in ('swarm','private'):
                selected=[]
                for r in source:
                    if r['condition']!=condition or r['mode']!='trim' or int(r['n_active'])!=10:
                        continue
                    if not math.isfinite(float(r['R'])):
                        continue
                    assert r['agents']=='1,2,3,4,5,6,7,8,9,10'
                    offset=offsets[r['phase']] if condition=='swarm' else 0
                    selected.append({'level':level,'width':width,'condition':condition,
                        'phase':r['phase'],'local_x':float(r['x']),'x':float(r['x'])+offset,
                        **{k:float(r[k]) for k,_ in METRICS}})
                selected.sort(key=lambda r:r['x'])
                assert all(b['x']>a['x'] for a,b in zip(selected,selected[1:]))
                rows.extend(selected)
                counts={p:sum(r['phase']==p for r in selected) for p in PHASES}
                facts.append({'level':level,'width':width,'condition':condition,'points_by_phase':counts,
                    'max_distance_between_observations_tokens':max([b['x']-a['x'] for a,b in zip(selected,selected[1:])],default=0)})
    for width in (100,200,400):
        fig,axes=plt.subplots(4,4,figsize=(16,10),sharex='col',sharey='row')
        for col,level in enumerate(range(1,5)):
            for condition,color,label in (('swarm','#2476d2','Swarm'),('private','#e57532','Private')):
                selected=[r for r in rows if r['level']==level and r['width']==width and r['condition']==condition]
                for ax,(key,title) in zip(axes[:,col],METRICS):
                    ax.plot([r['x']/1000 for r in selected],[r[key] for r in selected],
                            marker='o',ms=3,lw=1.6,color=color,label=label)
            axes[0,col].set_title(f'Level {level}')
            axes[-1,col].set_xlabel('Cumulative mean own reasoning tokens (thousands)')
            for ax in axes[:,col]:
                ax.grid(alpha=.2);ax.set_axisbelow(True)
            axes[0,col].set_ylim(0,1.02)
            axes[1,col].set_ylim(0,1.02)
            axes[2,col].set_ylim(bottom=0)
            axes[3,col].set_ylim(0,11)
        for row,(_,title) in enumerate(METRICS):
            axes[row,0].set_ylabel(title)
        axes[0,0].legend(loc='lower left')
        fig.suptitle(f'Joined saved trajectories | W={width}, stride={width//2} | ten authors at every measured point',fontsize=14)
        fig.text(.5,.015,'Same window width in all phases; original phase-wise windows, placed cumulatively. Lines bridge unobserved gaps; no interpolated samples. Not wall time.',ha='center',fontsize=9)
        fig.tight_layout(rect=(0,.04,1,.96))
        fig.savefig(OUT/f'joined_w{width}.png',dpi=150)
        plt.close(fig)
    with (OUT/'joined.csv').open('w',encoding='utf-8',newline='') as f:
        writer=csv.DictWriter(f,fieldnames=list(rows[0]));writer.writeheader();writer.writerows(rows)
    write_json(OUT/'manifest.json',{'source':str(SOURCE),'channel':'reasoning','widths':[100,200,400],
        'generation_calls':0,'embedding_calls':0,'facts':facts,'limitations':[
            'These are joined phase-wise measurements, not a phase-blind continuous-window analysis.',
            'Each phase uses the common ten-author prefix; long tails do not enter these observations.',
            'Connecting lines are visual guides, not evidence between sparse points.',
            'Private starts at token zero and has solving only; no endpoints or time stretching are invented.',
            'One full pair per level; latest step-prompt repeats contain distribution only and are not spliced in.']})
    print(json.dumps(facts,indent=2))


if __name__=='__main__':
    main()
