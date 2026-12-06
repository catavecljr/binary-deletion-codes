"""Realize arbitrary one-letter endpoint matrices and verify all ranks by ordinary LCS."""
import argparse
from collections import Counter
from itertools import combinations, combinations_with_replacement, product
import json
from pathlib import Path


def realize(sizes, matrices):
    gaps = [[[] for _ in range(n)] for n in sizes]
    next_symbol = 1
    for (u,v),values in zip(combinations(range(3),2), matrices, strict=True):
        f, g = sizes[u], sizes[v]
        assert len(values) == f*g
        blocks = {}
        for i,j in product(range(f), range(g)):
            diagonal = values[(i-1)*g+j-1] if i and j else 0
            count = values[i*g+j]-1-diagonal
            assert count >= 0
            blocks[i,j] = tuple(range(next_symbol, next_symbol+count))
            next_symbol += count
        for i in range(f):
            for j in reversed(range(g)):
                gaps[u][i].extend(blocks[i,j])
        for j in range(g):
            for i in reversed(range(f)):
                gaps[v][j].extend(blocks[i,j])
    return [[x for block in row for x in [*block,0]] for row in gaps]


def endpoint_lcs(left, right):
    """DP prefix ranks at all designated zero matches, and overall pair LCS."""
    dp = [0]*(len(right)+1)
    ranks = []
    for x in left:
        prev = dp.copy()
        for j,y in enumerate(right,1):
            dp[j] = 1+prev[j-1] if x==y else max(dp[j-1],prev[j])
            if x==y==0:
                ranks.append(1+prev[j-1])
    return ranks, dp[-1]


def check(sizes, ms, m):
    words = realize(sizes,ms)
    pair_lcs = []
    for w,n in zip(words,sizes, strict=True):
        assert w.count(0)==n and max(Counter(w).values())<=m
    for (u,v),expected in zip(combinations(range(3),2),ms,strict=True):
        ranks,lcs = endpoint_lcs(words[u],words[v])
        assert ranks==list(expected) and lcs<=m
        pair_lcs.append(lcs)
    f,g,h = sizes
    a,b,c = ms
    size = len({(a[i*g+j],b[i*h+k],c[j*h+k])
                for i,j,k in product(range(f),range(g),range(h))})
    return dict(sizes=sizes, pair_lcs=pair_lcs, rank_image=size,
                alphabet=len(set().union(*map(set,words))), words=words)


def make_matrices(rows,cols,m):
    """Independent brute row-major generator for the optional small cross-check."""
    values = []
    def step():
        if len(values)==rows*cols:
            yield values.copy()
        else:
            i,j=divmod(len(values),cols)
            for x in range(1,m+1):
                if i and values[-cols]>x or j and values[-1]>x:
                    continue
                if i and j and values[-cols-1]>=x:
                    continue
                values.append(x)
                yield from step()
                values.pop()
    yield from step()


def pair_tests(m):
    checked = 0
    for f,g in product(range(1,m+1), repeat=2):
        for matrix in make_matrices(f,g,m):
            # A single occurrence in the third word is sufficient for this test.
            check((f,g,1),[matrix,[1]*f,[1]*g],m)
            checked += 1
    return checked


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('results',nargs='*',type=Path,help='JSON outputs of m4_rank')
    ap.add_argument('--all-pairs',action='store_true',help='verify every pair matrix at m=4')
    args=ap.parse_args()
    report={}
    if args.all_pairs:
        report['verified_pair_matrices_m4']=pair_tests(4)
    records=[]
    for path in args.results:
        row=json.loads(path.read_text(encoding='utf-8-sig'))
        rec=check(row['index_sizes'],row['witness_matrices'],4)
        assert rec['rank_image']==row['minimum']
        records.append(dict(type=row['type'],**rec))
    report['actual_minimizers']=records
    known=[]
    for h,g,f in combinations_with_replacement(range(1,5),3):
        if f+g+h<=8:
            continue
        ms=[[j+1 for i in range(f) for j in range(g)],
            [k+1 for i in range(f) for k in range(h)],
            [k+1 for j in range(g) for k in range(h)]]
        rec=check((f,g,h),ms,4)
        assert rec['rank_image']==g*h
        known.append(dict(sizes=[f,g,h],image=g*h))
    report['product_constructions']=known
    # High-support lower bound uses only the weight target from the seven positive
    # types and the diagonal-cube argument applicable to all triples.
    margins = []
    for count in range(4,11):
        minimum = None
        types = []
        for profile in combinations_with_replacement(range(1,5),count):
            cost = sum(max(b+2*a-2,4*(a+b+c-8)) for a,b,c in combinations(profile,3))
            margin = cost-4*(sum(profile)-8)
            if minimum is None or margin < minimum:
                minimum, types = margin, []
            if margin == minimum:
                types.append(profile)
        margins.append(dict(support=count,minimum_budget_margin=minimum,types=types))
    assert [row['minimum_budget_margin'] for row in margins]==[2,7,16,27,44,68,100]
    report['high_support']=margins
    print(json.dumps(report,separators=(',',':')))


if __name__=='__main__':
    main()
