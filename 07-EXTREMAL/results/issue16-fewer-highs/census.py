"""Price, modulo-four and row-capacity census on all one-to-five four-supported letters."""
from collections import Counter
from functools import lru_cache
from itertools import combinations_with_replacement, permutations, product
from pathlib import Path
import argparse
import json
import sys

here=Path(__file__).resolve().parent
sys.path.insert(0,str(here.parent/"issue16-four-remaining/h6-next"))
from bounds import face_minimum, price, projections, rank

rows=tuple(permutations(range(4)))
shapes=sorted(combinations_with_replacement(range(1,5),4),key=lambda c:(price(c),c))
orients={c:sorted(set(permutations(c))) for c in shapes}
def image(c,row):return tuple(c[j] for j in row)

def high_types(n,floor=0,fee=16):
    if n==0:
        yield ()
        return
    for i in range(floor,len(shapes)):
        c=shapes[i]
        if n*price(c)>fee:break
        for rest in high_types(n-1,i,fee-price(c)):
            yield (c,)+rest

def orbit_rows(groups,prev,stab):
    if not groups:
        yield prev
        return
    shape,m=groups[0]
    for batch in combinations_with_replacement(orients[shape],m):
        smaller=False
        new=[]
        for perm in stab:
            labels=tuple(sorted(image(c,perm) for c in batch))
            if labels<batch:
                smaller=True
                break
            if labels==batch:new.append(perm)
        if not smaller:yield from orbit_rows(groups[1:],prev+batch,new)

def burnside(h):
    fixed=Counter()
    for perm in rows:
        todo=set(product(range(1,5),repeat=4))
        dp={(0,0):1}
        while todo:
            c=min(todo)
            x=c
            length=0
            while x in todo:
                todo.remove(x)
                length+=1
                x=image(x,perm)
            assert x==c
            cost=length*price(c)
            if cost>16 or length>h:continue
            for j in range(length,h+1):
                for f in range(cost,17):
                    num=dp.get((j-length,f-cost),0)
                    if num:dp[j,f]=dp.get((j,f),0)+num
        fixed.update({f:dp[h,f] for f in range(17) if (h,f) in dp})
    assert all(x%24==0 for x in fixed.values())
    return Counter({f:x//24 for f,x in fixed.items()})

def compositions(n,k):
    if k==1:yield (n,);return
    for first in range(n+1):
        for tail in compositions(n-first,k-1):yield (first,)+tail

@lru_cache(maxsize=120000)
def min_loss(e,pub):return face_minimum(e,pub)

def admissible(cols):
    h=len(cols)
    pub=tuple(tuple(sorted(v)) for v in zip(*(projections(c) for c in cols)))
    face_rank=tuple(sum(map(rank,p)) for p in pub)
    min_spare=tuple((-p)%4 for p in face_rank)
    fee=sum(map(price,cols))
    H=tuple(map(sum,zip(*cols)))
    max_e=[25-h-((65-x+3)//4) for x in H]
    for deficit in range((16-fee)//4+1):
        slack=16-fee-4*deficit-sum(min_spare)
        if slack<0:continue
        assert slack%4==0
        for extra in compositions(slack//4,4):
            ell=tuple((r+c)//4+s for r,c,s in zip(face_rank,min_spare,extra))
            assert sum(ell)==4+sum(sum(c)-8 for c in cols)-deficit
            domains=[tuple(e for e in range(top+1) if min_loss(e,p)<=l) for top,p,l in zip(max_e,pub,ell)]
            if any(not d for d in domains):continue
            # A sparse letter has total <=8; deficit counts its missing copies from eight.
            # Each triple-private letter is used in three rows, so the four row maxima sum to
            # sum(H)+12*(25-h-s)+8*s-deficit. The row lengths sum to 260.
            max_sparse=(sum(H)+12*(25-h)-deficit-260)//4
            min_sparse=int(deficit>0)
            if max_sparse<min_sparse:continue
            possible={0}
            for ds in domains:possible={a+b for a in possible for b in ds}
            svals=[s for s in range(min_sparse,max_sparse+1) if 25-h-s in possible]
            if svals:yield dict(deficit=deficit,ell=ell,private_sizes=domains,sparse=svals)

if __name__=="__main__":
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument("h",type=int,choices=range(1,6))
    cli.add_argument("--out",type=Path,required=True)
    arg=cli.parse_args()
    enumerated=Counter()
    survivors=Counter()
    shapes_n=0
    choices=0
    with arg.out.open("w",encoding="ascii") as dest:
        for profile in high_types(arg.h):
            shapes_n+=1
            p_sum=sum(map(price,profile))
            for c in orbit_rows(tuple(Counter(profile).items()),(),rows):
                enumerated[p_sum]+=1
                candidates=list(admissible(c))
                if candidates:
                    survivors[p_sum]+=1
                    choices+=len(candidates)
                    dest.write(json.dumps(dict(high=c,fee=p_sum,capacities=candidates),separators=(",",":"))+"\n")
    assert enumerated==burnside(arg.h)
    print(json.dumps(dict(h=arg.h,shapes=shapes_n,orbits=enumerated,passing=survivors,allocations=choices)))
