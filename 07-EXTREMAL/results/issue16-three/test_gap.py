"""Small cross-checks. Usage: python -B test_gap.py /path/to/gap_search"""
import itertools
import json
import random
import subprocess
import sys
from functools import lru_cache


@lru_cache(maxsize=None)
def words(counts):
    if not sum(counts):
        return ("",)
    out = []
    for i, n in enumerate(counts):
        if n:
            left = list(counts)
            left[i] -= 1
            out.extend(chr(48 + i) + w for w in words(tuple(left)))
    return tuple(out)


@lru_cache(maxsize=None)
def good(a, b):
    row = [0] * (len(b) + 1)
    for x in a:
        prev, row = row, [0]
        for j, y in enumerate(b):
            row.append(prev[j] + 1 if x == y else max(row[-1], prev[j + 1]))
    return row[-1] <= 4


def direct(cols):
    rows = sorted((words(tuple(x)) for x in zip(*cols)), key=len)
    return any(good(a, b) and any(good(b, c) and good(a, c) for c in rows[2])
               for a in rows[0] for b in rows[1])


def fmt(cols):
    return " ".join("".join(map(str, c)) for c in cols)


def query(profiles, *options):
    p = subprocess.run([sys.argv[1], *options], check=True, capture_output=True,
                       input="".join(fmt(c) + "\n" for c in profiles), text=True)
    results = [json.loads(s) for s in p.stdout.splitlines()]
    assert len(results) == len(profiles)
    return results


def main():
    rng = random.Random(49161)
    profiles = [[(4, 4, 4), (4, 4, 4)], [(4, 4, 4), (4, 4, 3)],
                [(0, 0, 0)], [(4, 0, 1), (0, 4, 2), (0, 0, 0)]]
    while len(profiles) < 48:
        cols = [tuple(rng.randrange(4) for _ in range(3))
                for _ in range(rng.choice((2, 3)))]
        if max(map(sum, zip(*cols))) <= 6:
            profiles.append(cols)
    expected = [direct(c) for c in profiles]
    for opts in [(), ("--input-order",), ("--plain",)]:
        for cols, feasible, r in zip(profiles, expected, query(profiles, "0", *opts)):
            assert r["profile"] == fmt(cols) and r["plain"] == ("--plain" in opts)
            assert r["status"] == ("SAT" if feasible else "UNSAT")
            if feasible:
                w = r["words"]
                for i in range(3):
                    assert len(w[i]) == sum(c[i] for c in cols)
                    assert all(w[i].count(chr(48+j)) == c[i] for j, c in enumerate(cols))
                assert all(good(a, b) for a, b in itertools.combinations(w, 2))
            else:
                core = [cols[i] for i in r["core_indices"]]
                assert fmt(core) == r["core"] and not direct(core)
    cut = query([[(2, 2, 2), (2, 2, 2)]], "1")[0]
    assert cut["status"] == "UNKNOWN" and "core" not in cut and cut["nodes"] == 1
    boundary = query([[(4, 0, 0)] * 16], "0", "--input-order")[0]
    assert boundary["status"] == "SAT" and len(boundary["words"][0]) == 64
    print(f"{len(profiles)} independent brute-force profiles in each of three modes; "
          "budget cutoff and 64-position boundary passed")


if __name__ == "__main__":
    main()
