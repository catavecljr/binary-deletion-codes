"""Prove conditional frequency exclusions by exact integer-weighted inequalities."""
from functools import lru_cache
from itertools import combinations, permutations, product
from math import gcd
from pathlib import Path
import json
import sys
from near_saturated_faces import RESULTS
sys.path.insert(0,str(RESULTS/"issue16-four-remaining"))
from q21_partition import cost,compatible


def cols(p):
    return tuple(tuple(map(int,s)) for s in p.split())


def sub(a,b):
    return all(x<=y for x,y in zip(a,b))


@lru_cache(maxsize=2048)
def orientations(ban):
    return tuple(sorted({tuple(sorted(tuple(c[i] for i in p) for c in ban)) for p in permutations(range(3))}))


@lru_cache(maxsize=4096)
def face_rules(fixed,bans):
    rules={}
    for ban in bans:
        for small in orientations(ban):
            attainable={0}
            for a in fixed:
                edges=sum(1<<i for i,c in enumerate(small) if sub(c,a))
                if edges:
                    more=set()
                    for m in attainable:
                        options=edges&~m
                        while options:
                            bit=options&-options;options-=bit
                            more.add(m|bit)
                    attainable.update(more)
            best=max(map(int.bit_count,attainable))
            for mask in attainable:
                if mask.bit_count()!=best:continue
                rest=[p for i,p in enumerate(small) if not (mask>>i)&1]
                if not rest:
                    raise ValueError("A forbidden triple already embeds in the fixed face")
                t=tuple(map(max,zip(*rest)))
                limit=len(rest)-1
                if t not in rules or limit<rules[t]:
                    rules[t]=limit
    return tuple(sorted(rules.items()))


def model(q,n,anchor,bans):
    fixed=cols(anchor)
    remaining=q-len(fixed)
    rows=[n-sum(c[i] for c in fixed) for i in range(4)]
    caps=(70*q+360-32*n,50*q+328-24*n,32*q+256-16*n,*((64,16,9,4,1,3)*4))
    room=tuple(x-sum(y) for x,y in zip(caps,zip(*map(cost,fixed))))
    rules=[]
    for face in combinations(range(4),3):
        f=tuple(sorted(tuple(c[i] for i in face) for c in fixed))
        for p,limit in face_rules(f,bans):
            threshold=[0]*4
            for i,v in zip(face,p):threshold[i]=v
            rules.append((tuple(threshold),limit))
    bounds={}
    for c in product(range(5),repeat=4):
        if sum(c[:3])>=10:continue
        cap=min([remaining]+[u//v for u,v in zip(room,cost(c)) if v]+[u//v for u,v in zip(rows,c) if v])
        if not cap or any(not compatible(c,a) for a in fixed):continue
        cap=min([cap]+[b for t,b in rules if sub(t,c)])
        if cap:bounds[c]=cap
    patterns=list(bounds)
    inequalities=[[cost(c)[i] for c in patterns] for i in range(len(room))]
    limits=list(room)
    for t,b in rules:
        w=[int(sub(t,c)) for c in patterns]
        if sum(wi*u for wi,u in zip(w,bounds.values()))>b:
            inequalities.append(w);limits.append(b)
    # If two copies of incompatible columns both occur, their binary restrictions
    # would be a forbidden four-word pair of letters. The valid convex hull bound
    # for x/u + y/v <= 1 uses the two integer caps u,v.
    for i,c in enumerate(patterns):
        for j,d in enumerate(patterns[:i]):
            if compatible(c,d):continue
            u,v=bounds[c],bounds[d]
            w=[0]*len(patterns);w[i]=v;w[j]=u
            inequalities.append(w);limits.append(u*v)
    eq=[[1]*len(patterns)]+[[c[i] for c in patterns] for i in range(4)]
    return patterns,list(bounds.values()),eq,[remaining]+rows,inequalities,limits


def verify_dual(model,alpha,weights):
    keys,bound,eq,targets,ineq,limits=model
    assert len(alpha)==len(eq)==len(targets) and len(weights)==len(ineq)==len(limits)
    assert all(type(v) is int for v in alpha+weights) and min(weights,default=0)>=0
    lhs=sum(x*y for x,y in zip(alpha,targets))-sum(x*y for x,y in zip(weights,limits))
    rhs=sum(u*max(0,sum(a*eq[j][i] for j,a in enumerate(alpha))-sum(b*ineq[j][i] for j,b in enumerate(weights) if b))
            for i,u in enumerate(bound))
    return lhs-rhs


def find_dual(data):
    import numpy as np
    from scipy.optimize import linprog
    from scipy.sparse import csc_matrix, hstack, identity
    points,bounds,E,tar,A,b=data
    mat=hstack([csc_matrix(E).T,-csc_matrix(A).T,-identity(len(points))],format="csc")
    result=linprog([-x for x in tar]+b+bounds,A_ub=mat,b_ub=np.zeros(len(points)),
                   bounds=[(-1,1)]*len(E)+[(0,1)]*len(A)+[(0,None)]*len(points),method="highs")
    assert result.success
    if result.fun>=-1e-7:return None
    for scale in (1000,10**6,10**9):
        multipliers=[round(z*scale) for z in result.x[:len(E)+len(A)]]
        g=0
        for v in multipliers:g=gcd(g,v)
        if not g:continue
        alpha=[v//g for v in multipliers[:len(E)]]
        weights=[v//g for v in multipliers[len(E):]]
        gap=verify_dual(data,alpha,weights)
        if gap>0:
            return dict(alpha=alpha,penalties=[(i,w) for i,w in enumerate(weights) if w],margin=gap)
    return None
