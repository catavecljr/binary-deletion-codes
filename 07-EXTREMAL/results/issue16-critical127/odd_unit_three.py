"""Face divisibility and exact integer capacities for loss three, price slack one."""
from collections import Counter
from functools import lru_cache
from itertools import combinations,combinations_with_replacement
import json

from projected_price import rank,selected_charge


TYPES=('1134','1144','1224','1234','1244','1334','2224','2234')
FACES=tuple(combinations(range(4),3))


def options(s):
    f=tuple(map(int,s))
    g=sum(f)-8
    ranks=[rank(tuple(f[i] for i in t)) for t in FACES]
    D=sum(ranks)-4*g
    all_choices=[]
    for size in range(5):
        for chosen in combinations(FACES,size):
            cost=selected_charge(f,chosen)
            loads=tuple(r-4*(sum(f[i] for i in t)-8)*(t in chosen) for r,t in zip(ranks,FACES))
            all_choices.append((cost,len(chosen),loads,chosen))
    best=min(x[0] for x in all_choices)
    # Prefer fewer nonzero units. Either choice in a tie is necessary.
    _,_,loads,chosen=min((z for z in all_choices if z[0]==best),key=lambda z:(sum(z[2]),z[1],z[2]))
    return D,2*D-best,loads,chosen


def partitions(n,lo=1):
    if not n:
        yield ()
    for i in range(lo,n+1):
        for tail in partitions(n-i,i):
            yield (i,)+tail


def partitions_with_shapes(cols,residue):
    """Necessary relaxation: different faces of one high column must use different bins."""
    loads=sorted((tuple(sorted((w for w in row if w),reverse=True)) for row in cols),key=lambda x:(len(x),sum(x)),reverse=True)
    total=sum(map(sum,loads))+residue
    assert total%4==0

    @lru_cache(maxsize=None)
    def possible(i,remaining):
        if i==len(loads):
            return sum(remaining)==residue
        values=loads[i]
        def distribute(j,avail,updated):
            if j==len(values):
                return possible(i+1,tuple(sorted(avail+updated)))
            last=None
            for n,a in enumerate(avail):
                if a==last or a<values[j]:
                    continue
                last=a
                if distribute(j+1,avail[:n]+avail[n+1:],updated+(a-values[j],)):
                    return True
            return False
        return distribute(0,remaining,())

    return [p for p in partitions(total//4) if len(p)>=max(map(len,loads)) and possible(0,tuple(4*n for n in p))]


def main():
    info={s:options(s) for s in TYPES}
    rows=[]
    for n in range(1,7):
        for cols in combinations_with_replacement(TYPES,n):
            R=12-sum(info[s][0] for s in cols)
            spare=4-2*R-sum(info[s][1] for s in cols)
            if R<0 or spare not in (0,4):
                continue
            shapes=partitions_with_shapes([info[s][2] for s in cols],R)
            rows.append(dict(columns=cols,rank_slack=R,price_units=spare//4,deficient_faces=shapes))
    print(json.dumps(dict(types=info,arithmetic_profiles=len(rows),
                          surviving=sum(bool(x['deficient_faces']) for x in rows),cases=rows)))


if __name__=='__main__':
    main()
