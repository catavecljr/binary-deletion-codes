"""Replay the split-letter seed and independently validate the search ledger."""

import argparse
import itertools
import json
from collections import Counter
from pathlib import Path

from verify import lcs


def check_words(words, q, n):
    assert len(words) == 3 and all(len(w) == n for w in words)
    assert all(set(w) <= set(range(q)) and max(Counter(w).values()) <= 4 for w in words)
    lengths = [lcs(a, b) for a, b in itertools.combinations(words, 2)]
    assert max(lengths) <= 4
    return lengths


def split_seed():
    rows = ["66661111222233000044445555", "77775555444433330022221111",
            "03214032154032540366667777"]
    core = "32143215432543"
    assert rows[2] == core.replace("3", "03") + "6"*4 + "7"*4
    words = [tuple(map(int, s)) for s in rows]
    for t in range(7):
        q, n = 8 + 3*t, 26 + 8*t
        lengths = check_words(words, q, n)
        assert lengths == [4]*3 and n == (8*q + 16)//3
        print(json.dumps(dict(q=q, n=n, pair_lcs=lengths, words=words if t == 0 else None)))
        words = [(q+i,)*4 + w + (q+(i-1)%3,)*4 for i, w in enumerate(words)]


def check_ledger(profiles, ledger, cores=None):
    entries = [json.loads(s) for s in ledger.read_text().splitlines()]
    inputs = [s.split() for s in profiles.read_text().splitlines()]
    assert inputs and len(inputs) == len(entries) and len({tuple(p) for p in inputs}) == len(inputs)
    counts = Counter()
    restrictions = set()
    for profile, entry in zip(inputs, entries):
        assert entry["profile"].split() == profile
        assert entry["status"] in {"SAT", "UNSAT", "UNKNOWN"}
        assert all(sum(int(col[i]) for col in profile) == 21 for i in range(3))
        counts[entry["status"]] += 1
        if entry["status"] == "UNSAT":
            indices = entry["core_indices"]
            assert indices == sorted(set(indices)) and all(0 <= i < len(profile) for i in indices)
            core = tuple(entry["core"].split())
            assert 0 < len(core) <= 4 and core == tuple(profile[i] for i in indices)
            restrictions.add(core)
        if entry["status"] == "SAT":
            words = [list(map(int, w)) for w in entry["words"]]
            assert all([w.count(i) for w in words] == list(map(int, col))
                       for i, col in enumerate(profile))
            print(json.dumps(dict(q=6, n=21, words=words, pair_lcs=check_words(words, 6, 21))))
    print(json.dumps(dict(q=6, n=21, profiles=len(inputs), outcomes=counts), sort_keys=True))
    assert len(inputs) == 22 and counts == {"UNSAT": 22}
    if cores:
        cores.write_text("".join(" ".join(c) + "\n" for c in sorted(restrictions)), encoding="ascii")


def check_cores(profiles, results):
    inputs = profiles.read_text().splitlines()
    records = [json.loads(s) for s in results.read_text().splitlines()]
    assert inputs and inputs == [r["profile"] for r in records]
    assert all(r["status"] == "UNSAT" and r["plain"] and not r["cached"] for r in records)
    print(json.dumps(dict(plain_cores=len(records), statuses=["UNSAT"], nodes=sum(r["nodes"] for r in records))))


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--ledger", type=Path, nargs=2, metavar=("PROFILES", "RESULTS"))
    parser.add_argument("--cores-out", type=Path)
    parser.add_argument("--plain-ledger", type=Path, nargs=2)
    args = parser.parse_args()
    split_seed()
    if args.ledger:
        check_ledger(*args.ledger, cores=args.cores_out)
    if args.plain_ledger:
        check_cores(*args.plain_ledger)
