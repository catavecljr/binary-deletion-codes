"""Independent finite oracle for anchor_search / anchor2_search.

Usage: python -B test_anchor.py /path/to/solver
"""
import itertools
import json
import random
import subprocess
import sys
from functools import lru_cache


@lru_cache(None)
def words(counts):
    if not sum(counts):
        return ("",)
    out = []
    for i, k in enumerate(counts):
        if k:
            rest = list(counts)
            rest[i] -= 1
            out.extend(chr(48+i) + s for s in words(tuple(rest)))
    return tuple(out)


@lru_cache(None)
def lcs(a, b):
    row = [0] * (len(b)+1)
    for x in a:
        prev, row = row, [0]
        for j, y in enumerate(b):
            row.append(prev[j]+1 if x == y else max(prev[j+1], row[-1]))
    return row[-1]


def direct(profile):
    a, b, c = sorted(map(words, zip(*profile)), key=len)
    return any(lcs(s, t) <= 4 and any(lcs(s, u) <= 4 and lcs(t, u) <= 4 for u in c)
               for s in a for t in b)


def fmt(profile):
    return " ".join("".join(map(str, col)) for col in profile)


def run(profiles, *args):
    data = "".join(fmt(p) + "\n" for p in profiles)
    proc = subprocess.run([sys.argv[1], *args], input=data, capture_output=True,
                          text=True, check=True)
    result = list(map(json.loads, proc.stdout.splitlines()))
    assert len(result) == len(profiles)
    return result


def check(profile, result):
    assert fmt(profile) == result["profile"]
    if result["status"] == "SAT":
        sequence = result["words"]
        for i, w in enumerate(sequence):
            assert len(w) == sum(col[i] for col in profile)
            assert all(w.count(chr(48+j)) == col[i] for j, col in enumerate(profile))
        assert all(lcs(a, b) <= 4 for a, b in itertools.combinations(sequence, 2))
    elif result["status"] == "UNSAT":
        idx = result["core_indices"]
        assert sorted(set(idx)) == idx
        sub = [profile[i] for i in idx]
        assert fmt(sub) == result["core"] and not direct(sub)
    else:
        assert "core" not in result


def main():
    rand = random.Random(4788849)
    profiles = [[(4,4,4), (4,4,4)], [(4,4,4), (4,4,3)],
                [(1,1,1)]*4, [(1,1,1)]*5,
                [(2,1,1), (1,2,1), (1,1,2), (1,1,1)], [(0,0,0)]]
    while len(profiles) < 64:
        p = [tuple(rand.randrange(3) for _ in range(3))
             for _ in range(rand.choice((2,3,4)))]
        if max(map(sum, zip(*p))) <= 6:
            profiles.append(p)
    answers = list(map(direct, profiles))
    for opts in [(), ("--input-order",), ("--plain",), ("--rank-boxes",),
                 ("--rank-boxes","--ordered-labels")]:
        records = run(profiles, "0", "--cap", "64", *opts)
        for p, rec, yes in zip(profiles, records, answers):
            assert rec["status"] == ("SAT" if yes else "UNSAT")
            check(p, rec)
        if not opts:
            assert any(rec["merge_checks"] > 0 for rec in records)
    limited = run([[(2,2,2)]*3], "1")[0]
    assert limited["status"] == "UNKNOWN" and "core" not in limited and limited["nodes"] == 1
    sparse_unsat = [(4,4,4), (4,4,4), (0,4,3)]
    with_sparse = run([sparse_unsat], "0")[0]
    assert with_sparse["status"] == "UNSAT" and with_sparse["core_indices"] == [0,1]
    check(sparse_unsat, with_sparse)
    boundary = [(4,0,0)]*16
    check(boundary, run([boundary], "0")[0])
    split=[run(profiles,"0","--rank-boxes","--ordered-labels","--part",str(i),"--parts","3")
           for i in range(3)]
    for row,(p,yes) in enumerate(zip(profiles,answers)):
        pieces=[shard[row] for shard in split]
        assert all(r["part"]==i and r["parts"]==3 for i,r in enumerate(pieces))
        assert all(r["status"] in {"SAT","PIECE_UNSAT"} for r in pieces)
        assert any(r["status"]=="SAT" for r in pieces)==yes
        for r in pieces:
            if r["status"]=="SAT":
                check(p,r)
            else:
                assert "core" not in r
    print("64 direct-oracle profiles in 5 modes and 3 complementary partitions; sparse restoration and 64-position boundary passed")


if __name__ == "__main__":
    main()
