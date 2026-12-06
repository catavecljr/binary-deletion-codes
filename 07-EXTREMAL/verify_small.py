"""Exhaustive small comparisons for the finite-core and local-list formulas."""

from collections import Counter
from functools import cache
from itertools import combinations, product

from verify_binary import clique


@cache
def spectrum(word, length):
    return frozenset(combinations_as_words(word, length))


def combinations_as_words(word, length):
    for indices in combinations(range(len(word)), length):
        yield tuple(word[index] for index in indices)


def candidates(q, n, m):
    for word in product(range(q), repeat=n):
        if max(Counter(word).values(), default=0) <= m:
            yield word


def full_graph(words, cutoff):
    balls = [spectrum(word, cutoff + 1) for word in words]
    return [
        sum(1 << j for j in range(i + 1, len(balls)) if ball.isdisjoint(balls[j]))
        for i, ball in enumerate(balls)
    ]


def independent_threshold(q, m, k):
    for n in range(q * m, m, -1):
        graph = full_graph(list(candidates(q, n, m)), m)
        if clique(graph, (1 << len(graph)) - 1, k) is not None:
            return n
    raise ValueError("Empty feasible range")


@cache
def three_word_profiles(m, e):
    if e == 0:
        return {(0, 0, 0)}
    words = [
        word
        for length in range(e, m * e + 1)
        for word in candidates(e, length, m)
        if len(set(word)) == e
    ]
    balls = [spectrum(word, m + 1) for word in words]
    followers = [
        {j for j in range(i, len(words)) if ball.isdisjoint(balls[j])}
        for i, ball in enumerate(balls)
    ]
    return {
        tuple(sorted(map(len, (words[i], words[j], words[k]))))
        for i, successors in enumerate(followers)
        for j in successors
        for k in successors & followers[j]
    }


def arithmetic_threshold(m, q):
    best = 0
    for e in range(min(q, m**3) + 1):
        remaining = q - e
        for profile in three_word_profiles(m, e):
            for r in range(m):
                offsets = sorted(((r - length + m - 1) // m for length in profile), reverse=True)
                candidates_for_quotient = [remaining - offsets[0]]
                for count in range(1, 4):
                    candidates_for_quotient.append((2 * remaining - sum(offsets[:count])) // count)
                best = max(best, m * min(candidates_for_quotient) + r)
    return best


def check_core():
    for m, q in ((1, 3), (1, 4), (1, 5), (2, 3)):
        expected = independent_threshold(q, m, 3)
        actual = arithmetic_threshold(m, q)
        if actual != expected:
            raise ValueError(f"Core mismatch: {m=}, {q=}, {expected=}, {actual=}")
        print(f"core/direct n_max {m=} {q=} k=3: {actual}")

    for m in (2, 3):
        n = 3 * m - 1
        words = list(candidates(3, n, m))
        graph = full_graph(words, m)
        root = (1 << len(graph)) - 1
        if clique(graph, root, 3) is None or clique(graph, root, 4) is not None:
            raise ValueError("Ternary case disagrees with size six")
        print(f"ternary q=3 {m=} {n=} candidates={len(words)} M=6")

    for m in (2, 3, 4, 5, 12):
        seed = []
        for shift in range(3):
            word = [1, 2] * (m - 1) + [1] + [0] * m
            seed.append(tuple((letter + shift) % 3 for letter in word))
        if not check_seed_lcs(seed, m):
            raise ValueError(f"Bad cyclic seed: {m=}")
    print("cyclic seed checked for m=2,3,4,5,12")


def check_seed_lcs(words, m):
    """Quadratic LCS DP, independent of deletion spectra."""
    for a, b in combinations(words, 2):
        row = [0] * (len(b) + 1)
        for a_letter in a:
            previous = row
            row = [0]
            for j, b_letter in enumerate(b):
                if a_letter == b_letter:
                    row.append(previous[j] + 1)
                else:
                    row.append(max(row[-1], previous[j + 1]))
        if row[-1] > m:
            return False
    return True


def rank_count(j):
    return sum(min(v) + max(v) <= j + 1 for v in product(range(1, j + 1), repeat=3))


def check_rank():
    for j in range(1, 15):
        h = j // 2
        boundary = 6 * h * h if j % 2 == 0 else 6 * h * (h + 1) + 1
        if rank_count(j) != (j**3 + boundary) // 2:
            raise ValueError(f"Bad rank count: {j=}")
    print("rank counts agree for j=1,...,14")


def check_lists():
    for r in range(7):
        n = r + 2
        expected = 1 + (r + 1 + (r + 2) // 2) // 2
        constant_center = (0,) * r
        universe = list(product(range(2), repeat=n))
        all_centers = list(product(range(2), repeat=r))
        best = 0
        for center in all_centers:
            words = [w for w in universe if center in spectrum(w, r)]
            graph = full_graph(words, r)
            root = (1 << len(graph)) - 1
            upper = r + 2
            actual = next(size for size in range(upper + 1, 0, -1) if clique(graph, root, size) is not None)
            if actual > upper or (center == constant_center and actual != expected):
                raise ValueError(f"List mismatch: {n=}, {center=}, {actual=}")
            best = max(best, actual)
        print(f"local s=2 {r=} constant={expected} max_center={best}")


def main():
    check_rank()
    check_core()
    check_lists()


if __name__ == "__main__":
    main()
