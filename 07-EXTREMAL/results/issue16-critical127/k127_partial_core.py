"""Allow omitted high projections to spend the independent small-core rank slack."""
from collections import Counter
from pathlib import Path
import argparse
import json

from k127_cases import INFO
from odd_unit_three import FACES


def reductions(core):
    cols=core['columns']
    faces={tuple(r['vertices']):i for i,r in enumerate(core['faces'])}
    datum=[]
    for col in cols:
        order=sorted((x,v) for v,x in enumerate(col) if x)
        label=''.join(str(x) for x,v in order)
        d,eta,weights,_=INFO[label]
        parts=tuple((faces[tuple(sorted(order[i][1] for i in f))],w) for f,w in zip(FACES,weights))
        datum.append((d,eta,parts))
    for subset in range(1,(1<<len(cols))-1):
        selected=[j for j in range(len(cols)) if subset>>j&1]
        rank=sum(datum[j][0] for j in selected)
        if rank>12:
            continue
        eta=sum(datum[j][1] for j in selected)
        used=Counter()
        for j in selected:
            for t,w in datum[j][2]:
                used[t]+=w
        gap=sum(4*core['faces'][t]['ell']-w for t,w in used.items())
        assert gap>=0 and (rank+gap)%4==0
        spare=4-2*gap-eta
        if spare not in (0,4) or spare<4*core['spare']:
            continue
        number=(rank+gap)//4
        zero_price_two=number==2 and gap==0 and eta==0 and core['spare']==0
        if number in (1,3) or zero_price_two:
            yield dict(columns=selected,faces=sorted(used),rank_gap=gap,spare=spare//4,loss=number)


if __name__=='__main__':
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('cores',type=Path)
    cli.add_argument('totals',type=Path)
    cli.add_argument('--out',type=Path)
    args=cli.parse_args()
    src=json.loads(args.totals.read_text(encoding='utf8'))
    wanted=set(src.get('result',src)['remaining'])
    results=[]
    for i,raw in enumerate(args.cores.read_text(encoding='utf8').splitlines()):
        if i in wanted:
            row=json.loads(raw)
            obstruction=next(reductions(row),None)
            results.append(dict(i=i,profile=row['profile'],obstruction=obstruction))
    live=[r for r in results if r['obstruction'] is None]
    if args.out:
        args.out.write_text(json.dumps(dict(remaining=[r['i'] for r in live],records=results),indent=2)+'\n',encoding='utf8')
    print(json.dumps(dict(before=len(results),remaining=len(live),by_profile=Counter(r['profile'] for r in live),
                          excluded=Counter(r['obstruction']['loss'] for r in results if r['obstruction']))))
