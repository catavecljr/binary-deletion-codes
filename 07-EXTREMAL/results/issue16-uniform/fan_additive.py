"""Check the finite curve incidence, split prescriptions, and every row quota."""
from collections import Counter
from functools import lru_cache
from itertools import combinations
from math import comb
from pathlib import Path
from random import Random
import json


@lru_cache(maxsize=None)
def curves(m):
    polys=[]
    for a in range(-(m//10),m//10+1):
        for b in range(-(m//9),m//9+1):
            base=[a*(j-4)*(j-5)//2+b*(j-4) for j in range(10)]
            for c in range(1-min(base),m-max(base)+1):polys.append((a,b,c))
    Random(749).shuffle(polys)
    return polys


def partition(vertices,residues):
    pending=[];groups=[]
    for v in vertices:
        pending.append(v)
        for z in range(1,len(pending)+1):
            group=next((f for f in combinations(pending,z) if not sum(residues[i] for i in f)%4),None)
            if group is not None:
                groups.append(group)
                pending=[i for i in pending if i not in group]
                break
        assert len(pending)<=3
    return groups,pending


def plan(k,x,below,lengths):
    m,r=divmod(k,10);fibers=[];offset=0
    for j in range(10):
        size=m+(j<r);fibers.append(range(offset,offset+size));offset+=size
    C=comb(k,3);D=comb(k-1,2);upper=24*D-(25*x+3*k-1)//(3*k);n=upper-below
    L=72*C-8*x-k*n;h,w=divmod(L,8);e=24*h-x
    assert 8*e>=11*k and 0<=h<=len(curves(m))
    line_sets=[set() for _ in range(k)];local=[0]*k;lines=[]
    for a,b,c in curves(m)[:h]:
        line=[fibers[j][a*(j-4)*(j-5)//2+b*(j-4)+c-1] for j in range(10)]
        for v,l in zip(line,lengths):line_sets[v].add(len(lines));local[v]+=l
        lines.append(line)
    preliminary=[n+(i<w) for i in range(k)]
    d=[D-36*len(s) for s in line_sets]
    base=[28*di+val for di,val in zip(d,local)]
    mod4=[(b-a)%4 for a,b in zip(base,preliminary)]
    assert not sum(mod4)%4
    groups=[];remaining=[]
    for fiber in fibers:
        picked,pending=partition(fiber,mod4);groups.extend(picked);remaining.extend(pending)
    mixed,tail=partition(remaining,mod4);assert not tail and len(remaining)<=30
    transfers=[(grp[0],i,mod4[i],set(grp)) for grp in mixed+groups for i in grp[1:]]
    E=len(transfers);T=2*e-E
    profits=[0]*k
    for a,b,t,_ in transfers:profits[a]+=4-t;profits[b]+=t
    assert all((x+y-z)%4==0 for x,y,z in zip(base,profits,preliminary))
    p=[(-(x+y-z)//4)%3 for x,y,z in zip(base,profits,preliminary)]
    more=T-sum(p);assert more>=0 and more%3==0
    for i in range(more//3):p[i%k]+=3
    assert max(p)<=14 and sum(p)==T
    quotas=[(x+y+4*t-z)//12 for x,y,t,z in zip(base,profits,p,preliminary)]
    assert sum(quotas)==C-120*h
    assert all(x+y+4*t-12*q==z for x,y,t,q,z in zip(base,profits,p,quotas,preliminary))
    avail=p.copy();assigned=set();max_forbidden=0;max_common=0
    for a,b,_,group in transfers:
        common=line_sets[a]&line_sets[b];max_common=max(max_common,len(common))
        ban=set(group)
        for ident in common:ban.update(lines[ident])
        max_forbidden=max(max_forbidden,len(ban))
        donor=next(i for i,v in enumerate(avail) if v and i not in ban);avail[donor]-=1
        face=frozenset((a,b,donor));assert len(face)==3 and face not in assigned
        assigned.add(face)
    assert max_common<=m//5+1
    endpoints=[i for i,v in enumerate(avail) for _ in range(v)]
    full=e-E;assert len(endpoints)==2*full and all(i<j for i,j in zip(endpoints,endpoints[full:]))
    H=max(map(len,line_sets));discrepancy3=max(abs(3*q-di) for q,di in zip(quotas,d))
    assert k*(k-2)>12*(24*H+(discrepancy3+2)//3+17)
    assert 200*h-8*e+w==k*(24*D-n) and e+7*C-24*h==7*C-x
    return dict(k=k,x=x,upper_minus_n=below,n=n,h=h,e=e,splits=E,full_edges=full,
                mixed_vertices=len(remaining),max_excluded=max_forbidden,loss=L,trimmed=w)


if __name__=='__main__':
    words=json.loads(Path(__file__).with_name('fan-words.json').read_bytes())['rows']
    cases=[(1000,0,1),(1000,1240,0),(1003,11960,0),(1003,17500,1),(1000,120040,0)]
    print(json.dumps([plan(k,x,below,list(map(len,words))) for k,x,below in cases]))
