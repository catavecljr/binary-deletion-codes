"""Restore all private columns satisfying an oriented row deficit."""
from collections import defaultdict
from functools import lru_cache
from itertools import product
from bounds import rank


@lru_cache(None)
def exact(e,l,k,goal):
    assert 4*e-sum(goal)==16-l
    kinds=[]
    for c in product(range(1,5),repeat=3):
        d=tuple(4-x for x in c);g=sum(c)-8;f=rank(c)-4*g
        if g>0 and f<=k and all(x<=t for x,t in zip(d,goal)):kinds.append((d,f,c))
    out=[]
    def go(start,left,need,slack,cols,large):
        if not left:
            if not any(need):out.append(cols)
            return
        for i in range(start,len(kinds)):
            d,fee,c=kinds[i];sp=sum(c);big=int(sp>=11)
            if fee>slack or large+big>3:continue
            rest=tuple(x-y for x,y in zip(need,d))
            if min(rest)<0 or max(rest)>3*(left-1):continue
            go(i+int(sp==12),left-1,rest,slack-fee,cols+(c,),large+big)
    go(0,e,goal,k,(),0)
    return out


def splits(domains,target):
    pool=defaultdict(list)
    for a,b in product(domains[0],domains[1]):
        key=tuple(t-x-y for t,x,y in zip(target,a,b))
        if min(key)>=0:pool[key].append((a,b))
    for c,d in product(domains[2],domains[3]):
        key=tuple(x+y for x,y in zip(c,d))
        for a,b in pool.get(key,()):yield (a,b,c,d)
