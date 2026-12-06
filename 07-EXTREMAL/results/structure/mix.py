"""Balanced orbit mixture from J. Omitted letters still get constant words."""
from itertools import combinations
from math import comb
import json
import sys
from construct import glue


def mix(k, q):
    if k < 4 or q < k:
        raise ValueError('require k>=4, q>=k')
    seen = set()
    orbits = []
    for T in combinations(range(k), 3):
        if T in seen:
            continue
        orbit = [tuple((i+j)%k for i in T) for j in range(k)]
        keys = {tuple(sorted(S)) for S in orbit}
        seen.update(keys)
        if len(keys) == k:
            orbits.append(orbit)
    C0 = k*len(orbits)
    assert C0 == comb(k,3)-(k//3 if k%3 == 0 else 0)
    if q < C0:
        raise ValueError('not enough letters for one per full-orbit triple')
    t = min(len(orbits),(q-C0)//(2*k))
    rich = [[0,1,2,0],[1,1,0,0,2,2],[2,2,0,0,1,1]]
    cheap = [[0,0]]*3
    words,e = glue(k,((S,rich if i<t else cheap)
                     for i,orb in enumerate(orbits) for S in orb))
    assert e == C0+2*k*t <= q
    assert all(k*len(w)==5*e+C0 for w in words)
    return dict(m=2,k=k,q=q,n=len(words[0]),used=e,full_orbits=len(orbits),
                upgrades=t,extra_words=words)


if __name__ == '__main__':
    print(json.dumps(mix(*map(int, sys.argv[1:]))))

