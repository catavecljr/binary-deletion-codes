"""Reconstruct the five-row seeds at q=68,69 and verify their strict-LIS lengths."""
from itertools import combinations
import json
from math import prod

from earlier import assign_shorts, square
from four_block import inspect


def build(q):
    marked = {(0, 1, 4): 4, (2, 3, 4): 4}
    short = assign_shorts(5, marked, [2]*5)
    deleted = set(marked) if q == 68 else {(1,3,4),(1,2,4),(1,2,3)}
    split = {} if q == 68 else {(2,3,4): 2, (1,2,4): 3}
    parts = [[] for _ in range(5)]
    offset = 0
    for face in combinations(range(5), 3):
        c = short[face]
        a, b = (i for i in face if i != c)
        x = split.get(face, 0)
        for i, local in zip((a,b,c), square(x)):
            if face in deleted:
                local = [x-1 for x in local if x != 0]
            key = prod(i-j for j in face if j != i)
            parts[i].append((key, face, [x+offset for x in local]))
        offset += 7 + bool(x) - (face in deleted)
    rows = [[x for _, _, block in sorted(row) for x in block] for row in parts]
    pre = list(map(len, rows))
    assert pre == {68: [140,140,140,140,142], 69: [144,142,141,141,141]}[q] and offset == q
    n = min(pre)
    _, result = inspect([row[:n] for row in rows], q, [n]*5, 5*n-8*q)
    result.update(short={''.join(map(str, f)): i for f, i in sorted(short.items())}, pre=pre)
    return result


if __name__ == '__main__':
    print(json.dumps([build(q) for q in (68,69)]))
