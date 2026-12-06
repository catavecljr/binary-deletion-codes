"""Reconstruct the exceptional small onset constructions on five, six and seven rows."""
from collections import Counter
from itertools import combinations
from math import comb, prod
import json
from earlier import assign_shorts, lcs, square


def solve(k, s):
    if (k, s) == (5, 0):
        special, edges = [], []
    elif (k, s) == (5, 1):
        special = [(0, 1, 2, 1, False), (0, 1, 3, 1, True),
                   (1, 2, 4, 3, True), (3, 4, 0, 2, True)]
        edges = []
    elif (k, s) == (5, 2):
        special = [(0, 1, 2, 2, True), (1, 3, 0, 1, False), (0, 4, 1, 1, False)]
        edges = []
    elif (k, s) == (5, 3):
        special, edges = [], [(0, 1), (2, 3), (0, 4)]
    elif (k, s) == (6, 2):
        special = [(1, v, 0, 2, True) for v in (2, 3)] + [(0, v, 1, 2, True) for v in (4, 5)]
        edges = [(0, 1)] * 2
    elif (k, s) == (6, 3):
        special, edges = [], [(0, 1)] * 3
    elif (k, s) == (7, 2):
        special = [(0, 1, 2, 2, False), (3, 4, 5, 2, False), (2, 5, 6, 2, True)]
        edges = []
    elif (k, s) == (7, 3):
        special = [(0, i, i + 3, 1, False) for i in (1, 2, 3)]
        edges = []
    elif (k, s) == (7, 4):
        special, edges = [], [(0,1), (2,3), (4,5), (0,6)]
    else:
        raise ValueError((k, s))
    by_face = {tuple(sorted((a,b,c))): (a,b,c,x,weak) for a,b,c,x,weak in special}
    quota = {5: [2]*5, 6: [4,4,3,3,3,3], 7: [5]*7}[k]
    chosen = assign_shorts(k, {f: v[2] for f,v in by_face.items()}, quota)
    parts = [[] for _ in range(k)]
    next_letter = 0
    for f, c in chosen.items():
        if f in by_face:
            a, b, _, x, weak = by_face[f]
        else:
            a, b = (i for i in f if i != c)
            x, weak = 0, False
        block = square(x)
        if weak:
            block = tuple([v - 1 for v in w if v] for w in block)
        for i, local in zip((a,b,c),block):
            key = prod(i-j for j in f if j!=i)
            parts[i].append((key, f, [v+next_letter for v in local]))
        next_letter += 7 + bool(x) - weak
    rows = [[v for _,_,piece in sorted(pp) for v in piece] for pp in parts]
    for i,j in edges:
        rows[i][:0] = [next_letter]*4
        rows[j].extend([next_letter]*4)
        next_letter += 1
    assert next_letter == 7 * comb(k, 3) + s
    n = (8 * next_letter + 16 * comb(k, 3)) // k
    assert all(len(row)>=n for row in rows)
    rows = [row[:n] for row in rows]
    assert all(max(Counter(row).values()) <= 4 for row in rows)
    pair = [lcs(a,b) for a,b in combinations(rows,2)]
    assert max(pair) <= 4
    return dict(k=k, q=next_letter, n=n, pair_lcs=pair)


if __name__ == '__main__':
    cases = [(5, s) for s in range(4)] + [(6,2), (6,3), (7,2), (7,3), (7,4)]
    print(json.dumps([solve(k,s) for k,s in cases]))
