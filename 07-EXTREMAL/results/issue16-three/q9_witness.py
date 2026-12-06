"""Verify the nine-letter endpoint directly from its three literal words."""
from collections import Counter
from itertools import combinations
import argparse
import json


WORDS = (
    "66660011114500228453333227777",
    "88885544442355117230000116666",
    "77773322221063434105555448888",
)


def lcs(left, right):
    row = [0] * (len(right) + 1)
    for x in left:
        previous, row = row, [0]
        for j, y in enumerate(right, 1):
            row.append(1 + previous[j-1] if x == y else max(previous[j], row[-1]))
    return row[-1]


def exact_subsequences(word, size):
    layers = [{""}] + [set() for _ in range(size)]
    for symbol in word:
        for k in range(size, 0, -1):
            layers[k].update(s + symbol for s in layers[k-1])
    return layers[size]


def verify():
    alphabet = "012345678"
    counts = [Counter(w) for w in WORDS]
    assert all(len(w) == 29 and set(w) == set(alphabet) for w in WORDS)
    columns = ["".join(str(c[a]) for c in counts) for a in alphabet]
    assert columns == "442 442 424 424 244 244 441 414 144".split()
    pairs = list(combinations(range(3), 2))
    five = [exact_subsequences(w, 5) for w in WORDS]
    intersections = [len(five[i] & five[j]) for i, j in pairs]
    lengths = [lcs(WORDS[i], WORDS[j]) for i, j in pairs]
    four = ["0000", "2222", "4444"]
    for (i, j), w in zip(pairs, four):
        assert all(WORDS[r].count(w[0]) >= 4 for r in (i, j))
    assert intersections == [0, 0, 0] and lengths == [4, 4, 4]
    return dict(q=9, n=29, words=WORDS, columns=columns, lcs=lengths,
                common_length_four=four, distinct_length_five=list(map(len, five)),
                common_length_five=intersections)


def translated(t):
    if t < 1:
        raise ValueError("the nine-letter seed starts at t=1")
    words = [list(map(int, w)) for w in WORDS]
    for j in range(t-1):
        x, y, z = range(9+3*j, 12+3*j)
        u, v, w = words
        words = [[x]*4 + u + [z]*4, [y]*4 + v + [x]*4, [z]*4 + w + [y]*4]
    q, n = 6+3*t, 21+8*t
    assert set().union(*map(set, words)) == set(range(q))
    assert all(len(w) == n and max(Counter(w).values()) == 4 for w in words)
    lengths = [lcs(a, b) for a, b in combinations(words, 2)]
    assert lengths == [4, 4, 4] and n == (8*q+16)//3
    return dict(t=t, q=q, n=n, words=words, lcs=lengths)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    options = parser.add_mutually_exclusive_group()
    options.add_argument("--t", type=int, help="print a translated witness, using integer labels")
    options.add_argument("--finite", action="store_true", help="print the ten upper-endpoint representatives")
    args = parser.parse_args()
    seed = verify()
    cases = range(1, 11) if args.finite else (() if args.t is None else (args.t,))
    for t in cases:
        print(json.dumps(translated(t), separators=(",", ":")))
    if not cases:
        print(json.dumps(seed, separators=(",", ":")))
