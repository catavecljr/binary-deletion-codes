"""python -B frontier.py m j b core.json, where core.json is a list of three integer lists."""
import json
import sys
from collections import Counter
from itertools import combinations
from construct import square
from verify import lcs


def ceil(x,y):
    return -((-x)//y)


def first(m,j,b,w):
    if m < 1 or j not in range(3) or len(w) != 3 or any(type(x) is not int for v in w for x in v):
        raise ValueError('bad parameters or alphabet')
    if any(set(v) != set(w[0]) or max(Counter(v).values(),default=0)>m for v in w):
        raise ValueError('need shared support and bounded multiplicity')
    if any(lcs(v,z)>m for v,z in combinations(w,2)):
        raise ValueError('bad LCS')
    e = len(set(w[0]))
    a = list(map(len,w))
    c = [ceil(b-t,m) for t in a]
    delta = sum(a)-2*m*e
    loss = sum((t-b)%m for t in a)
    ok = sum(c) <= 2*(j-e)
    assert ok == (delta-loss >= 3*b-2*m*j)
    u = max(ceil(max(3,e)-j,3),ceil(m+1-b,2*m),max(c)-j+e) if ok else None
    return dict(m=m,j=j,b=b,lengths=a,e=e,delta=delta,loss=loss,
                first_u=u,first_q=None if u is None else 3*u+j)


def examples():
    cases = 0
    for m in range(1,7):
        for w in [[[],[],[]]]+[square(m,e) for e in range(1,2*m)]:
            for j in range(3):
                for b in range(-m,4*m+1):
                    r = first(m,j,b,w)
                    for u in range(31):
                        q,n = 3*u+j,2*m*u+b
                        s = q-r['e']
                        d = [max(0,ceil(n-len(v),m)) for v in w]
                        ok = q>=3 and n>m and max(d)<=s and sum(d)<=2*s
                        assert ok == (r['first_u'] is not None and u>=r['first_u'])
                        cases += 1
    return dict(direct_checks=cases, square=[dict(d=d,**first(3,j,2*j+d,square(3,5)))
                                              for j in range(3) for d in [2,3,4]])


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Assertions must be enabled')
    if len(sys.argv)==1:
        result = examples()
    else:
        _,m,j,b,path=sys.argv
        with open(path,encoding='utf-8-sig') as f:
            result=first(int(m),int(j),int(b),json.load(f))
    print(json.dumps(result,indent=2))

