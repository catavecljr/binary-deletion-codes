"""Replay the two new three-word families and the scope of the seven-letter grid."""
from collections import Counter
from itertools import combinations
import json
from math import comb
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "structure"))
from construct import grid, short_roles


def lcs(first, second):
    previous = [0] * (len(second) + 1)
    for symbol in first:
        current = [0]
        for j, other in enumerate(second, 1):
            if symbol == other:
                current.append(previous[j - 1] + 1)
            else:
                current.append(max(current[-1], previous[j]))
        previous = current
    return previous[-1]


def verify(words, q, n):
    assert n > 4 and all(len(w) == n for w in words)
    for word in words:
        assert set(word) <= set(range(q)) and max(Counter(word).values()) <= 4
    overlaps = [lcs(a, b) for a, b in combinations(words, 2)]
    assert max(overlaps) <= 4
    return overlaps


def report(**fields):
    print(json.dumps(fields, separators=(",", ":")))


def check_three():
    # The paper labels the first seed 1..6, the second 0..7.
    seeds = [
        (6, 20, 1, ("55551111222233334444", "66664444333322221111", "21321432143255556666")),
        (8, 25, 0, ("6666011112222333344445555", "7777555544443333222211110", "3210000432154325436666777")),
    ]
    for first_q, first_n, offset, rows in seeds:
        words = [[int(c) - offset for c in row] for row in rows]
        for t in range(7):
            q = first_q + 3*t
            n = first_n + 8*t
            overlaps = verify(words, q, n)
            assert overlaps == [4, 4, 4] and (8*q + 16)//3 == n + 1
            fields = dict(k=3, q=q, t=t, n=n, upper=n+1, pair_lcs=overlaps)
            if t == 0:
                fields["extra_words"] = words
            report(**fields)
            words = [[q+i]*4 + words[i] + [q+(i-1)%3]*4 for i in range(3)]


def check_grid():
    # Reuse the repository's actual cyclic short-role constructor, and measure
    # the resulting profiles independently of the closed-form degree test.
    count = 0
    gaps = 0
    for k in range(4, 19):
        c = comb(k, 3)
        d = comb(k-1, 2)
        roles = short_roles(k)
        assert len(roles) == c and all(v in triple for triple, v in roles.items())
        short = Counter(roles.values())
        units = [7*d - 3*short[i] for i in range(k)]
        expected = {6*d: k} if k%3 else {6*d-2: k//3, 6*d+1: 2*k//3}
        assert Counter(units) == expected
        for s in range(3*k+1):
            q = 7*c + s
            h, r = divmod(2*q + 4*c, k)
            deficits = [max(0, h-u) for u in units]
            fits = sum(deficits) <= 2*s and max(deficits) <= s
            assert fits == (k%3 != 0 or s >= k//3)
            assert (8*q+16*c)//k - 4*h == (4*r)//k
            gaps += int(not fits)
            count += 1
    report(k_range=[4,18], s_range="0..3k", degree_tests=count, grid_rejections=gaps)

    # Using the same grid generator and independently checking the actual words
    # covers all four possible integer gaps and both sides of the k=6 cutoff.
    for k, s in [(4, 0), (4, 1), (5, 1), (5, 2), (6, 1), (6, 2), (6, 3)]:
        c = comb(k, 3)
        q = 7*c+s
        n = 4*((2*q+4*c)//k)
        if (k, s) == (6, 1):
            try:
                grid(4, k, q)
            except ValueError as error:
                assert str(error) == "This seed does not certify the requested parameters"
            else:
                raise AssertionError("unexpected construction below the seed cutoff")
            report(k=k, q=q, s=s, grid_rejected=True)
            continue
        cert = grid(4, k, q)
        assert cert["n"] == n and cert["core_letters"] == 7*c
        overlaps = verify(cert["extra_words"], q, n)
        report(k=k, q=q, s=s, n=n, upper=(8*q+16*c)//k, pair_lcs=overlaps)


if __name__ == "__main__":
    check_three()
    check_grid()
