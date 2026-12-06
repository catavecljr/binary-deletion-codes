"""Independently count rank-admissible spectra at the three small unresolved lengths."""
from collections import Counter
from itertools import product
import json


def penalty(deficit):
    a,b,c = sorted(4-d for d in deficit)
    rank = 0 if a==0 else a*b if a+b+c>8 else b+2*a-2
    return rank - 4*(a+b+c-8)


def fixed(q,n,perm):
    d = 4*q-n
    slack = 64-4*(3*n-8*q)
    if slack<0:
        return 0
    tab = [Counter() for _ in range(q+1)]
    tab[0][0,0,0,0] = 1
    seen = set()
    for col in product(range(min(4,d)+1),repeat=3):
        if col in seen:
            continue
        orbit=[]
        v=col
        while v not in seen:
            seen.add(v)
            orbit.append(v)
            v=tuple(v[r] for r in perm)
        assert v==col
        x,y,z=map(sum,zip(*orbit))
        cost=sum(penalty(p) for p in orbit)
        assert cost>=0
        if max(x,y,z)>d or cost>slack:
            continue
        for m in range(len(orbit),q+1):
            for (a,b,c,h),count in tab[m-len(orbit)].items():
                if a+x<=d and b+y<=d and c+z<=d and h+cost<=slack:
                    tab[m][a+x,b+y,c+z,h+cost] += count
    return sum(tab[q][d,d,d,h] for h in range(slack+1))


def run(q,n):
    id_,swap,cycle=(fixed(q,n,p) for p in ((0,1,2),(1,0,2),(1,2,0)))
    total=id_+3*swap+2*cycle
    assert total%6==0
    return dict(q=q,n=n,rank_identity=id_,rank_swap=swap,rank_cycle=cycle,rank_orbits=total//6)


if __name__=='__main__':
    for point in ((5,17),(5,18),(7,23),(7,24),(10,32)):
        print(json.dumps(run(*point),separators=(',',':')))
