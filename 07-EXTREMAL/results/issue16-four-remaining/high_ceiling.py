"""Check two high-support count inequalities and enumerate their small-residue histograms."""
import argparse
from functools import lru_cache
from itertools import combinations_with_replacement
import json
from pathlib import Path
import sys


def enumerate_tables(q,n,h,results):
    sys.path.insert(0,str((results/'issue16-four-small').resolve()))
    from q16_reduction import charges
    limits=(256,64,36,16,4)
    total=4*n
    candidates=[]
    duals=[(56,6,0),(54,4,2)]
    budgets=[a*q+256+w*4-u*h-6*total for a,u,w in duals]
    for row in combinations_with_replacement(range(5),4):
        cost=charges(row)
        S=sum(row);U=int(row[0]>0)
        slack=tuple(a+cost[0]+w*cost[4]-6*S-u*U for a,u,w in duals)
        assert min(slack)>=0
        if all(s<=b for s,b in zip(slack,budgets)):
            candidates.append((row,S,U,cost,slack))
    better=min(range(2),key=lambda i:budgets[i])
    if min(budgets)<0:return budgets,[]
    zero=[e for e in candidates if e[4][better]==0]
    positive=sorted([e for e in candidates if e[4][better]>0],key=lambda e:e[4][better],reverse=True)

    @lru_cache(None)
    def tails(k,left,mass,univ):
        if k==len(zero):
            return ((),) if (left,mass,univ)==(0,0,0) else ()
        row,s,u,_,_=zero[k]
        poss=[]
        for t in range(min(left,mass//s if s else left,univ if u else left-univ)+1):
            poss.extend((t,)+rest for rest in tails(k+1,left-t,mass-t*s,univ-t*u))
        return tuple(poss)

    tables=[]
    def visit(i,names,left,mass,univ,room,caps):
        if i==len(positive):
            for counts in tails(0,left,mass,univ):
                if any(sum(t*e[3][j] for t,e in zip(counts,zero))>caps[j] for j in range(5)):
                    continue
                if any(sum(t*e[4][j] for t,e in zip(counts,zero))>room[j] for j in range(2)):
                    continue
                out=sorted(names+[e[0] for t,e in zip(counts,zero) for _ in range(t)])
                tables.append(' '.join(''.join(map(str,r)) for r in out))
            return
        row,s,u,weights,slack=positive[i]
        bound=min(left,mass//s if s else left,univ if u else left-univ,
                  *(r//a for r,a in zip(room,slack) if a))
        for t in range(bound+1):
            next_caps=tuple(v-t*w for v,w in zip(caps,weights))
            if min(next_caps)<0:break
            visit(i+1,names+[row]*t,left-t,mass-t*s,univ-t*u,
                  tuple(v-t*w for v,w in zip(room,slack)),next_caps)
    visit(0,[],q,total,h,tuple(budgets),limits)
    tables.sort()
    return budgets,tables


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('results',type=Path)
    p.add_argument('q',type=int);p.add_argument('n',type=int);p.add_argument('h',type=int)
    p.add_argument('output',type=Path)
    a=p.parse_args()
    budgets,tables=enumerate_tables(a.q,a.n,a.h,a.results)
    a.output.write_bytes(''.join(x+'\n' for x in tables).encode())
    print(json.dumps(dict(q=a.q,n=a.n,h=a.h,budgets=budgets,histograms=len(tables))))
