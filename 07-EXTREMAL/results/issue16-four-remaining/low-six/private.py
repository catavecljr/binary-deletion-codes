"""Restore all private columns satisfying an oriented row deficit."""
from collections import defaultdict
from functools import lru_cache
from itertools import product
from bounds import rank


ORDINARY=('144 244 244 344 344 444','244 244 244 244 344 444','244 244 244 344 344 344')


RIGID={(5,2):('244 244 344 344 444',), (6,1):ORDINARY}


@lru_cache(None)
def exact(e,l,k,goal,zero):
    if (e,l) in RIGID:
        out=set()
        for base in RIGID[e,l]:
            for a in range(3):
                p=tuple(sorted(tuple(int(c[0] if i==a else c[1]) for i in range(3)) for c in base.split()))
                if not zero and tuple(sum(4-c[i] for c in p) for i in range(3))==goal:out.add(p)
        return tuple(sorted(out))
    kinds=[]
    for c in product(range(1,5),repeat=3):
        d=tuple(4-x for x in c);g=sum(c)-8;f=rank(c)-4*g
        if g>=0 and f<=k and all(x<=t for x,t in zip(d,goal)) and (g>0 or zero):kinds.append((d,f,c))
    out=[]
    def go(start,left,need,slack,z,cols,large):
        if not left:
            if not any(need) and z==0:out.append(cols)
            return
        for i in range(start,len(kinds)):
            d,fee,c=kinds[i];sp=sum(c);dz=int(sp==8);big=int(sp>=11)
            if fee>slack or dz>z or large+big>3:continue
            rest=tuple(x-y for x,y in zip(need,d))
            if min(rest)<0 or max(rest)>3*(left-1):continue
            go(i+int(sp==12),left-1,rest,slack-fee,z-dz,cols+(c,),large+big)
    go(0,e,goal,k,zero,(),0)
    return out


def splits(domains,target):
    pool=defaultdict(list)
    for a,b in product(domains[0],domains[1]):
        key=tuple(t-x-y for t,x,y in zip(target,a,b))
        if min(key)>=0:pool[key].append((a,b))
    for c,d in product(domains[2],domains[3]):
        key=tuple(x+y for x,y in zip(c,d))
        for a,b in pool.get(key,()):yield (a,b,c,d)
