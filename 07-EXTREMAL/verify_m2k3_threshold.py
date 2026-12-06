"""Check the three infinite constructions at their onsets and on a finite prefix."""
from collections import Counter
from itertools import combinations
from check_m2k3_vectors import lcs


def construction(q):
    h, residue = divmod(q, 3)
    seeds = (("12100", "20211", "01022"), ("00", "00", "00"), ("0120", "110022", "220011"))
    edge_counts = ((h - 1,) * 3, (h,) * 3, (h, h, h - 1))
    core = [list(map(int, word)) for word in seeds[residue]]
    next_letter = max(map(max, core)) + 1
    prefix, suffix = [[] for _ in core], [[] for _ in core]
    for (i, j), count in zip(combinations(range(3), 2), edge_counts[residue]):
        labels = range(next_letter, next_letter + count)
        prefix[i].extend(a for a in labels for _ in range(2))
        suffix[j].extend(a for a in reversed(labels) for _ in range(2))
        next_letter += count
    if next_letter != q:
        raise ValueError("incorrect alphabet size")
    return [p + c + s for p, c, s in zip(prefix, core, suffix)]


def main():
    for q in range(3, 31):
        code = construction(q)
        target = (4 * q + 4) // 3
        for word in code:
            if len(word) != target or max(Counter(word).values()) > 2:
                raise ValueError((q, word))
        lengths = [lcs(x, y) for x, y in combinations(code, 2)]
        if max(lengths) > 2:
            raise ValueError((q, lengths))
        if q <= 5:
            spectra = [set(combinations(w, 3)) for w in code]
            intersections = [len(x & y) for x, y in combinations(spectra, 2)]
            if any(intersections):
                raise ValueError((q, intersections))
            print(f"q={q} n={target} words={code} LCS={lengths} "
                  f"spectrum_sizes={list(map(len, spectra))} intersections={intersections}")
    print("Constructions attain floor((4q+4)/3) at q=3..30; multiplicities and pairwise LCS checked.")


if __name__ == "__main__":
    main()
