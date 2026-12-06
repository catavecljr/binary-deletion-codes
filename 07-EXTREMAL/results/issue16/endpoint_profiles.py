"""Necessary multiplicity-profile filters for three LCS-4 words. No dependencies."""

import argparse
import itertools
import json
from collections import Counter
from functools import lru_cache
from pathlib import Path


def lcs(s, t):
    row = [0] * (len(t) + 1)
    for x in s:
        diag = 0
        for j, y in enumerate(t, 1):
            old = row[j]
            row[j] = diag + 1 if x == y else max(row[j - 1], old)
            diag = old
    return row[-1]


@lru_cache(None)
def binary(a, b):
    if a == 0 or b == 0:
        return ("0" * a + "1" * b,)
    return tuple("0" + w for w in binary(a - 1, b)) + tuple(
        "1" + w for w in binary(a, b - 1)
    )


@lru_cache(None)
def binary_ok(a, b):
    return lcs(a, b) <= 4


@lru_cache(None)
def pair_domains(x, y):
    aa, bb, cc = [binary(i, j) for i, j in zip(x, y)]
    return tuple((a, b, c) for a in aa for b in bb if binary_ok(a, b)
                 for c in cc if binary_ok(a, c) and binary_ok(b, c))


@lru_cache(100_000)
def reconstruct(ab, ac, bc):
    # The next letter must head both incident two-letter projections.
    edges = [ab, ac.replace("1", "2"), bc.translate(str.maketrans("01", "12"))]
    offsets = [0, 0, 0]
    ans = []
    while any(i < len(w) for i, w in zip(offsets, edges)):
        heads = [w[i:i + 1] for w, i in zip(edges, offsets)]
        for letter, j, k in (("0", 0, 1), ("1", 0, 2), ("2", 1, 2)):
            if heads[j] == heads[k] == letter:
                ans.append(letter)
                offsets[j] += 1
                offsets[k] += 1
                break
        else:
            return None
    return "".join(ans)


def ternary_solution(columns):
    x, y, z = columns
    ab, ac, bc = pair_domains(x, y), pair_domains(x, z), pair_domains(y, z)
    for p in ab:
        for r in ac:
            for s in bc:
                words = []
                for triple in zip(p, r, s):
                    w = reconstruct(*triple)
                    if w is None or any(lcs(v, w) > 4 for v in words):
                        break
                    words.append(w)
                if len(words) == 3:
                    return words
    return None


PERMS = tuple(itertools.permutations(range(3)))
TYPES = tuple(itertools.product(range(5), repeat=3))
FULL = (4, 4, 4)


def orbit(columns):
    return {tuple(sorted(tuple(c[i] for i in p) for c in columns)) for p in PERMS}


def ternary_catalog():
    # Total deficiency is relative to a 3-word, 3-letter array full of fours.
    dense = [t for t in TYPES if sum(t) >= 9]
    cases = set()
    for cols in itertools.combinations_with_replacement(dense, 3):
        if sum(map(sum, cols)) >= 33 and cols.count(FULL) < 2:
            cases.add(min(orbit(cols)))
    forbidden = set()
    results = []
    for cols in sorted(cases):
        witness = ternary_solution(cols)
        results.append(dict(columns=cols, witness=witness))
        if witness is None:
            forbidden.update(orbit(cols))
        else:
            assert all(lcs(s, t) <= 4 for s, t in itertools.combinations(witness, 2))
            assert all(tuple(w.count(str(j)) for w in witness) == col
                       for j, col in enumerate(cols))
    return forbidden, results


def rank_cost(c):
    # M4-RANK.md: exact minima for positive excess, synchronized-layer bound
    # for the other shared types. A letter absent from a word has empty image.
    a, b, d = sorted(c)
    if a == 0:
        return 0
    if a + b + d > 8:
        return a * b
    return b + 2 * a - 2


def scan(q, n, forbidden, canonical=None):
    # Rows are distinguished. Nondecreasing columns quotient alphabet relabeling.
    # A column of cost C spends C - 4(sum(column)-8) units of the rank slack.
    budget = 64 - 4 * (3 * n - 8 * q)
    options = []
    for c in TYPES:
        charge = rank_cost(c) - 4 * (sum(c) - 8)
        assert charge >= 0
        if charge <= budget:
            options.append((c, charge, tuple(4 - k for k in c)))
    counts = Counter()

    def visit(start, remaining, slack, cols):
        if len(cols) == q:
            if remaining == (0, 0, 0):
                counts["rank"] += 1
                if cols.count(FULL) <= 1:
                    counts["binary"] += 1
                    if not any(t in forbidden for t in itertools.combinations(cols, 3)):
                        counts["ternary"] += 1
                        if canonical is not None:
                            canonical.add(min(orbit(cols)))
            return
        for j in range(start, len(options)):
            c, charge, d = options[j]
            if charge > slack or any(x > y for x, y in zip(d, remaining)):
                continue
            left = tuple(y - x for x, y in zip(d, remaining))
            if max(left) <= 4 * (q - len(cols) - 1):
                visit(j, left, slack - charge, cols + (c,))

    visit(0, (4 * q - n,) * 3, budget, ())
    return dict(q=q, n=n, rank_budget=budget, labeled_rows=dict(counts))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--profiles-out", type=Path,
                        help="write surviving q=6 profiles modulo word and letter permutations")
    parser.add_argument("--q8", action="store_true", help="also run the (8,26) profile filter")
    args = parser.parse_args()
    assert pair_domains(FULL, FULL) == ()
    rigid = pair_domains(FULL, (4, 4, 3))
    assert len(rigid) == 2
    forbidden, catalog = ternary_catalog()
    print(json.dumps(dict(rigid=rigid, ternary_catalog=catalog), sort_keys=True), flush=True)
    canonical = set()
    summary = scan(6, 21, forbidden, canonical)
    summary["surviving_row_and_column_orbits"] = len(canonical)
    print(json.dumps(summary, sort_keys=True), flush=True)
    if args.profiles_out:
        profiles = sorted(tuple(sorted(cols, key=lambda c: (sum(c), c), reverse=True))
                          for cols in canonical)
        with args.profiles_out.open("w", encoding="ascii", newline="\n") as output:
            for cols in profiles:
                assert all(min(c) > 0 for c in cols)
                output.write(" ".join("".join(map(str, c)) for c in cols) + "\n")
    if args.q8:
        print(json.dumps(scan(8, 26, forbidden), sort_keys=True), flush=True)


if __name__ == "__main__":
    main()
