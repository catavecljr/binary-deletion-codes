"""Run without -O. Independent word checker uses pairwise ordinary LCS DP."""
import json
import sys
from collections import Counter
from itertools import combinations, product
from math import comb, factorial, prod
import construct as gen
from mix import mix


def lcs(u, v):
    d = [0]*(len(v)+1)
    for x in u:
        old = d
        d = [0]
        for j, y in enumerate(v):
            d.append(old[j]+1 if x == y else max(old[j+1], d[-1]))
    return d[-1]


def check(r):
    m, k, n, q, w = (r[t] for t in ('m','k','n','q','extra_words'))
    assert n > m and len(w) == k
    for u in w:
        assert len(u) == n and all(type(x) is int and 0 <= x < q for x in u)
        assert max(Counter(u).values()) <= m
    for u, v in combinations(w, 2):
        assert lcs(u, v) <= m


def cubes():
    # All Boolean pair maps with prescribed diagonal, even without monotonicity.
    fs = [(0, a, b, 1) for a, b in product(range(2), repeat=2)]
    counts = Counter()
    for f, g, h in product(fs, repeat=3):
        pts = {(f[2*x+y], g[2*x+z], h[2*y+z]) for x, y, z in product(range(2), repeat=3)}
        counts[len(pts)] += 1
    assert min(counts) == 4
    gaps = {}
    for b in range(4, 81):
        least = min(sum(comb(c,t)*comb(b-c,3-t)*[1,1,2,4][t] for t in range(4))
                    -2*(b+c-4) for c in range(b+1))
        assert 2*least >= comb(b,3)
        if b <= 8:
            gaps[b] = least
    return dict(image_sizes=dict(sorted(counts.items())), min_double_gap=gaps)


def brute(m, e):
    # All valid prefixes. Track weak increase/decrease by last letter.
    counts = Counter()
    def go(up, down, size):
        counts[size] += 1
        for x in range(e):
            i, j = max(up[:x+1])+1, max(down[x:])+1
            if max(i,j) <= m:
                go(up[:x]+[i]+up[x+1:], down[:x]+[j]+down[x+1:], size+1)
    go([0]*e, [0]*e, 0)
    n = max(counts)
    assert n == sum(min(e, 2*i-1) for i in range(1,m+1))
    if e == 2*m-1:
        assert counts[n] == factorial(n)//prod(i+j+1 for i in range(m) for j in range(m))
    return [m, e, n, counts[n]]


def run():
    results = dict(cube=cubes(), alphabet=[brute(m,e) for m in range(1,4) for e in range(1,2*m)])
    for m in range(1,10):
        for e in range(1,2*m):
            for col in [True,False]:
                a,b,w = gen.square(m,e,col)
                assert len(w) == sum(min(e,2*i-1) for i in range(1,m+1))
                assert max(lcs(x,y) for x,y in combinations((a,b,w),2)) <= m
    tested = []
    for k in range(3,11):
        C = comb(k,3)
        Q = 3 if k == 3 else 3*C+2*k
        for q in range(Q, Q+2*k+1):
            r = gen.exact2(k,q)
            assert r['n'] == (4*q+4*C)//k
            check(r)
            tested.append((k,q))
    results['exact2_DP'] = dict(cases=len(tested), k=[3,10], q='Q through Q+2k inclusive, Q=3 for k=3')
    results['grid_DP'] = []
    for m,k,q in [(3,3,9),(3,3,54),(4,3,13),(3,4,45),(5,5,160)]:
        for col in [False,True]:
            r = gen.grid(m,k,q,col)
            check(r)
            assert r['n'] == m*((2*q+m*comb(k,3))//k)
        results['grid_DP'].append([m,k,q,r['n']])
    results['square_DP'] = 'm=1..9, e=1..2m-1, both readings'
    gaps = {}
    for h in range(3,81):
        vals = [2+sum(comb(c,t)*comb(h-c,3-t)*[1,1,2,4][t] for t in range(4))
                +2*comb(c,3)-4*(h+c-4) for c in range(h+1)]
        assert min(vals) >= 0
        if h >= 4:
            assert [c for c,v in enumerate(vals) if v==0] == ([2] if h==4 else [])
        if 4<=h<=7:
            gaps[h]=min(vals)/2
    results['J_min_gap']=gaps
    tested=0
    for k in range(4,11):
        c0=comb(k,3)-(k//3 if k%3==0 else 0)
        for t in range(c0//k+1):
            r=mix(k,c0+2*k*t+1)
            check(r)
            assert all(sum(x in w for w in r['extra_words'])==3 for x in range(r['used']))
            tested+=1
    results['mix_DP']=dict(cases=tested,k=[4,10],range='all orbit upgrade counts, one spare letter')
    return results


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Assertions must be enabled')
    if len(sys.argv) == 2:
        with open(sys.argv[1], encoding='utf-8-sig') as f:
            check(json.load(f))
        print('valid lower witness')
    else:
        print(json.dumps(run(), indent=2))

