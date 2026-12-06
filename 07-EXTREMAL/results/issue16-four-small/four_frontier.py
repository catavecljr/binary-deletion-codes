"""Construct four words on 4f, 4f+2, 4f+3, and 4f+5 symbols, 1 <= f <= 7."""

from collections import Counter
from itertools import combinations
import json
from math import prod


def face(f, split):
    """Two reverse block words and a truncated 4 x 4 grid with its center optionally split."""
    diagonals = sorted(range(-3, 4), key=lambda d: (abs(d), d))[:f]
    labels = {d: a for a, d in enumerate(sorted(diagonals))}
    center = labels[0]
    grid = [labels[i-j] for i in range(4) for j in range(4) if i-j in labels]

    def block(a, long_first):
        if a != center or split == 0:
            return [a] * 4
        return [a] * (4 if long_first else 4-split) + [f] * (split if long_first else 4)

    up = [a for j in range(f) for a in block(j, True)]
    down = [a for j in reversed(range(f)) for a in block(j, False)]
    third = [a for j in grid for a in ([f, center] if split and j == center else [j])]
    return up, down, third


def lcs(left, right):
    dp = [0] * (len(right) + 1)
    for a in left:
        diag = 0
        for j, b in enumerate(right, 1):
            before = dp[j]
            dp[j] = diag + 1 if a == b else max(dp[j], dp[j-1])
            diag = before
    return dp[-1]


def make(f, extra):
    if not 1 <= f <= 7 or extra not in (0, 2, 3, 5):
        raise ValueError('f must belong to [1,7] and extra to {0,2,3,5}')
    parts = [[] for _ in range(4)]
    offset = 0
    for omitted in range(4):
        vertices = sorted(set(range(4)) - {omitted})
        short = omitted ^ 1
        x, y = sorted(set(vertices) - {short})
        if extra == 3:
            split = (3, 3, 2, 0)[omitted]
        elif extra == 5:
            split = 1
        else:
            split = 0
        u, v, w = face(f, split)
        for i, word in ((x, u), (y, v), (short, w)):
            key = prod(i-j for j in vertices if i != j)
            parts[i].append((key, [offset + a for a in word]))
        offset += f + bool(split)
    rows = [[a for _, word in sorted(parts[i]) for a in word] for i in range(4)]
    edges = ((0, 1), (2, 3)) if extra == 2 else ((0, 2),) if extra == 5 else ()
    for x, y in edges:
        rows[x][:0] = [offset]*4
        rows[y].extend([offset]*4)
        offset += 1
    size = sum(min(f, 2*t-1) for t in range(1, 5))
    n = 8*f + size + 2*extra
    alphabet = set().union(*map(set, rows))
    multiplicities = [max(Counter(row).values()) for row in rows]
    pairs = [lcs(a,b) for a, b in combinations(rows, 2)]
    assert len(alphabet) == offset == 4*f+extra
    assert [len(w) for w in rows] == [n]*4 and max(multiplicities) == 4
    assert pairs == [4]*6
    return {'q': offset, 'n': n, 'base_letters': f, 'extra_letters': extra,
            'pair_lcs': pairs, 'maximum_multiplicity': multiplicities, 'words': rows}


if __name__ == '__main__':
    for f in range(1, 8):
        for extra in (0, 2, 3, 5):
            print(json.dumps(make(f, extra), separators=(',', ':')))
