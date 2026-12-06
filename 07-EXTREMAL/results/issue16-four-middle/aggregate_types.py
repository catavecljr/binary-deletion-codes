"""Enumerate sorted four-coordinate frequency histograms for the (12,36) boundary."""

from collections import Counter
from itertools import combinations_with_replacement
import argparse
from pathlib import Path
import json
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'issue16-four-small'))
from q16_reduction import charges


def candidates(q,n):
    cap=(256,64,36,16,4)
    if q>=20:
        multiplier,constant,weights=8,70,(1,0,2,2,0)
    elif q>=16:
        multiplier,constant,weights=8,72,(1,0,0,4,0)
    elif q>=12:
        multiplier,constant,weights=10,96,(1,0,0,2,4)
    else:
        multiplier,constant,weights=10,98,(1,0,0,0,6)
    budget=constant*q+sum(x*y for x,y in zip(weights,cap))-4*multiplier*n
    entries=[]
    for typ in combinations_with_replacement(range(5),4):
        cost=charges(typ)
        slack=constant+sum(w*x for w,x in zip(weights,cost))-multiplier*sum(typ)
        assert slack>=0
        if q>=20 and (50+cost[0]+2*cost[2]-6*sum(typ)>50*q+328-24*n
                      or 32+cost[0]-4*sum(typ)>32*q+256-16*n):
            continue
        if slack<=budget:
            entries.append((slack,sum(typ),cost,''.join(map(str,typ))))
    entries.sort(reverse=True)
    # A short suffix of five zero-penalty types is looked up by (columns,total).
    zero=[e for e in entries if e[0]==0]
    positive=[e for e in entries if e[0]>0]
    choices={}
    def catalog(i, counts, left, total, cost):
        if i==len(zero):
            choices.setdefault((q-left,total),[]).append((counts,cost))
            return
        _,s,v,_=zero[i]
        for k in range(left+1):
            c=tuple(x+k*y for x,y in zip(cost,v))
            if any(x>b for x,b in zip(c,cap)):break
            catalog(i+1,counts+(k,),left-k,total+k*s,c)
    catalog(0,(),q,0,(0,0,0,0,0))
    def visit(i, used,left,total,cost,room):
        if i==len(positive):
            for counts,plus in choices.get((left,total),[]):
                if all(x+y<=b for x,y,b in zip(cost,plus,cap)):
                    yield dict(used+[(c[3],k) for c,k in zip(zero,counts) if k])
            return
        slack,s,val,name=positive[i]
        maxk=min(left,room//slack)
        for k in range(maxk+1):
            c=tuple(x+k*y for x,y in zip(cost,val))
            if any(x>b for x,b in zip(c,cap)):break
            yield from visit(i+1,used+([(name,k)] if k else []),left-k,total-k*s,c,room-k*slack)
    yield from visit(0,[],q,4*n,(0,0,0,0,0),budget)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--q',type=int,default=12)
    parser.add_argument('--n',type=int,default=36)
    parser.add_argument('--output',type=Path,required=True)
    a=parser.parse_args()
    stats=Counter()
    with a.output.open('w',encoding='ascii') as f:
        for table in candidates(a.q,a.n):
            f.write(' '.join(c for c,k in sorted(table.items()) for _ in range(k))+'\n')
            stats[sum(k for c,k in table.items() if c[1:]=='444')]+=1
    print(json.dumps({'q':a.q,'n':a.n,'histograms':sum(stats.values()),'full_faces':stats}))
