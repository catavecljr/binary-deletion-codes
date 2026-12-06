"""Check the entire corner-budget argument and representative constructions."""

from collections import Counter
from itertools import combinations
import json

from verify_pr11_independent import lcs_length


def witnesses(q, m):
    h, r = divmod(q, 3)
    if r == 0:
        core = [
            tuple((symbol + shift) % 3 for symbol in [1, 2] * (m - 1) + [1] + [0] * m)
            for shift in range(3)
        ]
        edges, next_letter = (h - 1,) * 3, 3
    elif r == 1:
        core = [(0,) * m] * 3
        edges, next_letter = (h,) * 3, 1
    else:
        core = [
            (0, *((1, 2) * (m - 1)), 0),
            (1,) * m + (0,) * m + (2,) * m,
            (2,) * m + (0,) * m + (1,) * m,
        ]
        edges, next_letter = (h, h, h - 1), 3
    words = [list(word) for word in core]
    for (left, right), count in zip(combinations(range(3), 2), edges):
        block_symbols = list(range(next_letter, next_letter + count))
        next_letter += count
        words[left][:0] = [letter for letter in block_symbols for _ in range(m)]
        words[right].extend(letter for letter in reversed(block_symbols) for _ in range(m))
    if next_letter != q:
        raise ValueError(f"Construction exceeds the alphabet for {q=}, {m=}")
    return words


def check_corner_budget():
    max_surplus = 0
    profiles = 0
    for n_full in range(2):
        for n_strong in range(10):
            for n_weak in range(14):
                minimum_cells = 5 * n_full + 3 * n_strong + 2 * n_weak
                slack = 27 - minimum_cells
                if slack < 0:
                    continue
                unavoidable_non_corners = 3 * (n_full + n_strong) - 2 * min(slack, n_strong)
                if unavoidable_non_corners > 19:
                    continue
                profiles += 1
                max_surplus = max(max_surplus, 3 * n_full + 2 * n_strong + n_weak)
    if max_surplus != 16:
        raise ValueError("Corner-budget upper bound changed")
    return profiles, max_surplus


def main():
    trials = 0
    example = None
    for m in range(2, 15):
        for q in range(3, 19):
            h, r = divmod(q, 3)
            expected = 2 * h * m + (m - 1, m, 2 * m)[r]
            words = witnesses(q, m)
            if any(len(word) != expected or max(Counter(word).values()) > m for word in words):
                raise ValueError(f"Bad lengths or multiplicity bound for {q=}, {m=}")
            distances = [lcs_length(x, y) for x, y in combinations(words, 2)]
            if max(distances) > m:
                raise ValueError(f"LCS exceeds the threshold for {q=}, {m=}")
            if m == 3 and q == 5:
                example = {"q": q, "m": m, "length": expected,
                           "codewords": ["".join(map(str, word)) for word in words],
                           "pairwise_lcs": distances}
            trials += 1
    profiles, surplus = check_corner_budget()
    print(json.dumps({"construction_checks": trials, "q": [3, 18], "m": [2, 14],
                      "corner_budget_permitted_count_profiles": profiles,
                      "max_surplus_allowed_by_corner_budget": surplus,
                      "q5_m3_example": example}, indent=2))


if __name__ == "__main__":
    main()
