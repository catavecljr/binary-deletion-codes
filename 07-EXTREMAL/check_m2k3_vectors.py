"""Check enumerate_m2k3.py certificates with LCS dynamic programming.

Usage: python -B check_m2k3_vectors.py e0.json e1.json [...]
Pass --complete to require all nine alphabet sizes. Each input is one JSON
object (or a list of objects). e <= 3 additionally gets an unpruned check of
all word triples, independent of the multiplicity-profile reduction.
"""
import argparse
import json
from itertools import combinations, product
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def lcs(x, y):
    row = [0] * (len(y) + 1)
    for a in x:
        diagonal = 0
        for j, b in enumerate(y, 1):
            old = row[j]
            row[j] = diagonal + 1 if a == b else max(row[j - 1], old)
            diagonal = old
    return row[-1]


def verify_core(e, words):
    require(len(words) == 3, "a core needs three rows")
    for word in words:
        require(all(type(x) is int for x in word), "invalid letter")
        require(set(word) == set(range(e)), "incorrect common alphabet")
        require(all(word.count(x) <= 2 for x in word), "multiplicity exceeds two")
    require(all(lcs(x, y) <= 2 for x, y in combinations(words, 2)), "LCS exceeds two")


def all_small(e):
    # Directly enumerate words at every length, including equal words. Use
    # self-loops when their LCS permits them. Only the final lengths are sorted.
    words = [w for n in range(e, 2 * e + 1) for w in product(range(e), repeat=n)
             if all(1 <= w.count(x) <= 2 for x in range(e))]
    edges = [{j for j in range(i, len(words)) if lcs(w, words[j]) <= 2}
             for i, w in enumerate(words)]
    lengths = set()
    for i, neighbors in enumerate(edges):
        for j in neighbors:
            for k in neighbors & edges[j]:
                lengths.add(tuple(sorted(map(len, (words[i], words[j], words[k])))))
    return lengths


def audit(record):
    e = record["e"]
    require(type(e) is int and 0 <= e <= 8, "invalid alphabet size")
    seen = set()
    predicted = set()
    positive = 0
    for entry in record["patterns"]:
        f, d, core = entry["f"], tuple(entry["d"]), entry["core"]
        require(len(d) == 3 and all(type(x) is int and x >= 0 for x in d)
                and tuple(sorted(d)) == d and f in (0, 1), "invalid pattern key")
        require((f, d) not in seen, "duplicate pattern")
        seen.add((f, d))
        if core is None:
            continue
        positive += 1
        verify_core(e, core)
        counts = [tuple(word.count(x) for word in core) for x in range(e)]
        require(all(c.count(2) != 1 for c in counts), "unreduced profile")
        require(sum(c == (2, 2, 2) for c in counts) == f, "full count mismatch")
        for i in range(3):
            require(sum(c.count(2) == 2 and c[i] == 1 for c in counts) == d[i],
                    "double-pair count mismatch")
        # Each ordinary symbol can remain single or be doubled in any one row.
        options = {tuple(map(len, core))}
        for c in counts:
            if c == (1, 1, 1):
                options |= {tuple(n + (j == i) for j, n in enumerate(a))
                            for a in options for i in range(3)}
        predicted.update(tuple(sorted(a)) for a in options)

    expected = {
        (f, d)
        for f in (0, 1)
        for d in product(range(e + 1), repeat=3)
        if tuple(sorted(d)) == d and f + sum(d) <= e and e + 2 * f + sum(d) <= 8
    }
    require(seen == expected, "missing or unexpected multiplicity pattern")
    certified = set()
    for entry in record["vectors"]:
        lengths, words = tuple(entry["lengths"]), entry["words"]
        verify_core(e, words)
        require(lengths == tuple(map(len, words)) == tuple(sorted(lengths)),
                "vector label mismatch")
        require(lengths not in certified, "duplicate length vector")
        certified.add(lengths)
    require(certified == predicted, "vector set differs from positive profile expansion")
    if e <= 3:
        require(certified == all_small(e), "vector set differs from unpruned word triples")
    print(f"e={e} vector_witnesses={len(certified)} positive_profiles={positive} "
          f"null_profiles={len(seen) - positive} direct_word_oracle={e <= 3}")
    return e


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", nargs="+", type=Path)
    parser.add_argument("--complete", action="store_true")
    args = parser.parse_args()
    seen = set()
    for path in args.inputs:
        payload = json.loads(path.read_text(encoding="utf-8-sig"))
        for row in payload if isinstance(payload, list) else [payload]:
            e = audit(row)
            require(e not in seen, "duplicate alphabet size")
            seen.add(e)
    if args.complete:
        require(seen == set(range(9)), "missing alphabet size")


if __name__ == "__main__":
    main()
