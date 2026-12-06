"""Verify the nine-letter endpoint directly from its three literal words."""
from collections import Counter
from itertools import combinations
import json


WORDS = (
    "66660011114500228453333227777",
    "88885544442355117230000116666",
    "77773322221063434105555448888",
)


def lcs(left, right):
    table = [[0] * (len(right) + 1) for _ in range(len(left) + 1)]
    for i, x in enumerate(left, 1):
        for j, y in enumerate(right, 1):
            table[i][j] = (1 + table[i-1][j-1] if x == y
                           else max(table[i-1][j], table[i][j-1]))
    return table[-1][-1]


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


if __name__ == "__main__":
    print(json.dumps(verify(), separators=(",", ":")))
