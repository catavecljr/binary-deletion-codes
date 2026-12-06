"""StellarMind-sci's independent checks of PR #19's pinned mathematical claims."""
from bisect import bisect_left
from collections import Counter, defaultdict
from itertools import combinations
import json
from math import comb
from pathlib import Path
import runpy

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / "central-split"


def lcs_dp(a, b):
    row = [0] * (len(b) + 1)
    for x in a:
        d = 0
        for j, y in enumerate(b, 1):
            old = row[j]
            row[j] = d+1 if x == y else max(old, row[j-1])
            d = old
    return row[-1]


def lcs_sparse(a, b):
    positions = defaultdict(list)
    for j, y in enumerate(b):
        positions[y].append(j)
    ends = []
    for x in a:
        for j in reversed(positions[x]):
            p = bisect_left(ends, j)
            if p == len(ends):
                ends.append(j)
            else:
                ends[p] = j
    return len(ends)


def inspect(words, m, q, n, quadratic=False):
    assert all(len(w) == n and 0 <= min(w) <= max(w) < q and max(Counter(w).values()) <= m for w in words)
    overlaps = [lcs_sparse(a, b) for a, b in combinations(words, 2)]
    if quadratic:
        assert overlaps == [lcs_dp(a, b) for a, b in combinations(words, 2)]
    assert max(overlaps) <= m
    return overlaps


def make_seed(m, x):
    c = m - 1
    def block(i, left):
        if i == c and x:
            return ([c]*m + [2*m-1]*x if left else [c]*(m-x) + [2*m-1]*m)
        return [i]*m
    rising = sum((block(i, True) for i in range(2*m-1)), [])
    falling = sum((block(i, False) for i in reversed(range(2*m-1))), [])
    short = []
    for row in range(m):
        for col in range(m):
            if x and col == row:
                short.append(2*m-1)
            short.append(c+row-col)
    return rising, falling, short


def check_four():
    roles = [(0,1,2),(0,3,1),(2,3,0),(1,2,3)]
    for q in (28, 30, 31):
        pieces = [[] for _ in range(4)]
        used = 0
        for i, role in enumerate(roles):
            x = 2 if q == 31 and i in (0,2) else 0
            for v, word in zip(role, make_seed(4,x)):
                j,k = sorted(set(role)-{v})
                pieces[v].append(((v-j)*(v-k), [a+used for a in word]))
            used += 7 + bool(x)
        rows = [sum((word for _,word in sorted(parts)),[]) for parts in pieces]
        lengths = list(map(len,rows))
        assert lengths == ([78,74,78,74] if q == 31 else [72]*4)
        edges = {28:[], 30:[(0,1),(2,3)], 31:[(1,3)]}[q]
        for u,v in edges:
            rows[u][:0] = [used]*4
            rows[v] += [used]*4
            used += 1
        assert used == q
        print(json.dumps(dict(q=q, n=2*q+16, core_lengths=lengths,
                              lcs=inspect(rows,4,q,2*q+16,True))))
    published = json.loads((SOURCE/"k4-q31.json").read_text())
    assert len(published["words"])==4 and (published["q"],published["n"])==(31,78)
    assert inspect(published["words"],4,31,78,True) == [4]*6


def main():
    generator = runpy.run_path(str(SOURCE/"replay.py"))
    local = 0
    for m in range(2,13):
        for x in range(m):
            w = make_seed(m,x)
            assert list(map(len,w)) == [m*(2*m-1)+x,m*(2*m-1)+(m-x if x else 0),m*m+(m if x else 0)]
            assert all(lcs_dp(a,b)==m==lcs_sparse(a,b) for a,b in combinations(w,2))
            assert all(max(Counter(s).values())<=m for s in w)
            local += 1
    check_four()
    count = 0
    for m,max_k in [(2,7),(3,7),(4,12),(5,7),(6,7)]:
        for k in range(4,max_k+1):
            c = comb(k,3)
            threshold=(2*m-1)*c + (3 if m==4 else m+2)*k
            for q in range(threshold,threshold+2*k):
                data=generator["construct"](m,k,q)
                n,r=divmod(2*m*q + m*m*c,k)
                assert len(data["words"])==k
                assert all((target-a)%m==0 and a<=n for a,target in zip(data["core_lengths"],[n+r]+[n]*(k-1)))
                inspect(data["words"],m,q,n)
                count += 1
    for q in [28,*range(30,56)]:
        inspect(generator["k4_seed"](q)["words"],4,q,2*q+16,True)
    assert (local,count)==(77,320)
    print(json.dumps(dict(local=local,general_cases=count,small_k4=27,independent_bases=[28,30,31])))


if __name__ == "__main__":
    main()
