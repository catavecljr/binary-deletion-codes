"""Exhaustive endpoint-matrix superset for m=k=3 (integer standard library)."""
from collections import Counter
from functools import lru_cache
from itertools import permutations, product
from pathlib import Path
import argparse
import json


@lru_cache(None)
def matrices(f, g):
    rows = []
    prefix = []

    def extend():
        if len(prefix) == f*g:
            rows.append(tuple(prefix))
            return
        i, j = divmod(len(prefix), g)
        lower = max(1, prefix[-g] if i else 1, prefix[-1] if j else 1,
                    1 + prefix[-g-1] if i and j else 1)
        upper = 3 - min(f-i-1, g-j-1)
        for rank in range(lower, upper+1):
            prefix.append(rank)
            extend()
            prefix.pop()

    extend()
    return tuple(rows)


def candidates():
    options = set()
    statistics = []
    for f, g, h in ((3,3,3), (3,3,2), (3,3,1), (3,2,2)):
        target = 3*(f+g+h-6)
        masks = set()
        histogram = Counter()
        # Precompute the union over the third word's selected occurrence.
        for b, c in product(matrices(f,h), matrices(g,h)):
            yz = []
            for i,j in product(range(f),range(g)):
                block = 0
                for k in range(h):
                    block |= 1 << (3*(b[i*h+k]-1) + c[j*h+k]-1)
                yz.append(block)
            for a in matrices(f,g):
                mask = 0
                for x, block in zip(a,yz):
                    mask |= block << (9*(x-1))
                size = mask.bit_count()
                histogram[size] += 1
                if size == target:
                    masks.add(mask)
        assert min(histogram) >= target
        statistics.append(dict(type=[f,g,h], matrices=sum(histogram.values()),
                               minimum=min(histogram), tight_masks=len(masks)))
        for mask in masks:
            points = [(x,y,z) for x,y,z in product(range(3),repeat=3)
                      if mask & (1 << (9*x+3*y+z))]
            for p in permutations(range(3)):
                new_mask = sum(1 << (9*t[p[0]]+3*t[p[1]]+t[p[2]]) for t in points)
                # Coordinates (12,13,23) omit vertices (3,2,1), respectively.
                counts = tuple((h,g,f)[v] for v in p)[::-1]
                options.add((new_mask,counts))
    return statistics, options


def exact_cover(options):
    containing = [[pair for pair in options if pair[0] & (1<<i)] for i in range(27)]

    @lru_cache(None)
    def complete(remaining):
        if remaining == 0:
            return {(0,0,0,0)}
        first = (remaining & -remaining).bit_length()-1
        result = set()
        for mask, (f,g,h) in containing[first]:
            if mask & remaining != mask:
                continue
            for e,x,y,z in complete(remaining ^ mask):
                result.add((e+1,x+f,y+g,z+h))
        return result

    vectors = complete((1<<27)-1)
    equal = sorted({(e,*sorted((x,y,z))) for e,x,y,z in vectors if x%3==y%3==z%3})
    return dict(options=len(options), vectors=len(vectors), equal_residue_vectors=equal)


def verify_words(words,q,n):
    def lcs(u,v):
        dp=[0]*(len(v)+1)
        for x in u:
            prev=dp.copy()
            for j,y in enumerate(v,1):
                dp[j]=prev[j-1]+1 if x==y else max(prev[j],dp[j-1])
        return dp[-1]
    assert all(len(w)==n and set(w)<=set(range(q)) and max(Counter(w).values())<=3 for w in words)
    values=[lcs(words[i],words[j]) for i,j in ((0,1),(0,2),(1,2))]
    assert max(values)<=3
    return dict(q=q,n=n,pair_lcs=values)


def extend_three(words,q):
    # Place one new edge block on opposite sides of its two endpoints.
    # At each word the two edges on its side of the triangle have opposite roles.
    return [[q+i]*3+w+[(q+(i-1)%3)]*3 for i,w in enumerate(words)]


if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--q9',type=Path,help='Path to the frozen m3-q9.json witness')
    args=ap.parse_args()
    stat,options=candidates()
    report=dict(matrix_types=stat,cover=exact_cover(options))
    w=[list(map(int,t)) for t in ('0111222333','3332221110','2100032132')]
    witnesses=[]
    for q in range(4,56,3):
        if q in (4,7,55): witnesses.append(verify_words(w,q,2*q+2))
        w=extend_three(w,q)
    report['offset_two_witnesses']=witnesses
    if args.q9:
        words=json.loads(args.q9.read_text(encoding='utf-8'))['extra_words']
        witnesses=[]
        for q in range(9,55,3):
            if q in (9,54):witnesses.append(verify_words(words,q,2*q+3))
            words=extend_three(words,q)
        report['witnesses']=witnesses
    print(json.dumps(report,indent=2))
