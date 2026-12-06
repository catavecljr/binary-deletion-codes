"""Finite regression checks supplementing the T1 derivations. Python standard library."""
from itertools import combinations, product


def ceil_div(x, y):
    return -((-x) // y)


def degree_states(k, s):
    # Add one unordered edge at a time. Equal degree vectors share all continuations.
    states = {(0,) * k}
    edges = list(combinations(range(k), 2))
    for _ in range(s):
        states = {
            tuple(d + (i == a or i == b) for i, d in enumerate(ds))
            for ds in states for a, b in edges
        }
    return states


def main():
    tested_degrees = tested_lengths = 0
    for k in (2, 3, 4):
        for s in range(5):
            states = degree_states(k, s)
            for ds in product(range(s + 2), repeat=k):
                feasible = max(ds) <= s and sum(ds) <= 2 * s
                found = any(all(x <= y for x, y in zip(ds, out)) for out in states)
                if feasible != found:
                    raise ValueError((k, s, ds))
                tested_degrees += 1

    # Directly try lengths, including arithmetic candidates below the legal n > m.
    # Bounding L by s+e suffices since c_i >= -e and L + max(c_i) <= s.
    for m, k in product((1, 2, 3), (2, 3, 4)):
        for e, s in product(range(3), (0, 1, 2, 5, 26)):
            for a in product(range(m * e + 1), repeat=k):
                if tuple(sorted(a)) != a:
                    continue
                for r in range(m):
                    cs = sorted((ceil_div(r - x, m) for x in a), reverse=True)
                    formula = min(
                        [s - cs[0]]
                        + [(2 * s - sum(cs[:h])) // h for h in range(1, k + 1)]
                    )
                    brute = None
                    for ell in range(-1, s + e + 1):
                        demands = [max(0, ceil_div(m * ell + r - x, m)) for x in a]
                        if max(demands) <= s and sum(demands) <= 2 * s:
                            brute = ell
                    if formula != brute:
                        raise ValueError((m, k, e, s, a, r, formula, brute))
                    tested_lengths += 1
    counts = []
    for j in range(1, 11):
        brute = sum(min(z) + max(z) <= j + 1 for z in product(range(1, j + 1), repeat=3))
        h, parity = divmod(j, 2)
        boundary = 6 * h * (h + parity) + parity
        if brute != (j**3 + boundary) // 2:
            raise ValueError((j, brute, boundary))
        counts.append(brute)
    print(f"degree demand vectors checked = {tested_degrees}")
    print(f"integer length bounds checked = {tested_lengths}")
    print(f"H(1)..H(10) = {counts}")
    print("PASS")


if __name__ == "__main__":
    main()
