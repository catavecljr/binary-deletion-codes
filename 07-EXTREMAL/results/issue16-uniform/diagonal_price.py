"""Integer-only replay for the directed-distance diagonal bound."""
from collections import Counter
from itertools import combinations, combinations_with_replacement
import json
from projected_price import rank


def w(t):
    r=t%12
    return min(r,2*(12-r))


def main():
    assert all(w(i+j)<=w(i)+w(j) for i in range(12) for j in range(12))
    six=[a for a in combinations_with_replacement(range(15,25),3) if sum(a)==63]
    nine=[a for a in combinations_with_replacement(range(16,37),3) if sum(a)==88 and a[1]<28]
    assert max(sum(w(x-4) for x in a) for a in six)==18
    assert [sum(w(x-4) for x in a) for a in nine]==[16,16,13,10]
    cases={'1144','1244','1334','1344','1444','2244'}
    rest=[]
    for h in (4,5,6):
        for f in combinations_with_replacement(range(1,5),h):
            g=sum(f)-8
            d=sum(rank(t) for t in combinations(f,3))-4*g
            label=''.join(map(str,f))
            assert (27*g>12*d)==(label in cases)
            if label not in cases:
                continue
            ts=((1,2,3),) if label=='1334' else ((0,2,3),(1,2,3))
            deg=Counter(i for t in ts for i in t)
            gp=sum(sum(f[i] for i in t)-8 for t in ts)
            charge=8*(len(ts)-1)+26*(g-gp)+sum(w((1-deg[i])*x) for i,x in enumerate(f))
            assert charge<=12*d
            rest.append([label,charge,d])
    print(json.dumps(dict(distance=list(map(w,range(12))),six_loss_one=len(six),nine=nine,high_columns=rest)))


if __name__=='__main__':
    main()
