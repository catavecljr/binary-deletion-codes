"""Check five exact finite binary deletion-code optima (Python 3.10+)."""

import argparse
from itertools import combinations
from time import perf_counter


# (word length, number of deletions): explicit code, including both constants.
CODES = {
    (12, 3): (
        "000000000000", "111111111111", "000000001111", "000011111111",
        "111100000000", "111111110000", "000011110000", "111100001111",
        "001100001100", "100010010101", "110011110011", "010101101110",
    ),
    (12, 4): (
        "000000000000", "111111111111", "000000011111",
        "111110000000", "001110111100", "101001010101",
    ),
    (13, 4): (
        "0000000000000", "1111111111111", "0000000011111",
        "1111100000000", "0001111111100", "1110001010111",
        "0101010101000",
    ),
    (14, 5): (
        "00000000000000", "11111111111111", "11000000001111",
        "11111111000000", "00001111110011", "10101010101010",
    ),
    (15, 5): (
        "000000000000000", "111111111111111", "000000000111111",
        "111111000000000", "000111111111000", "111000111000111",
        "010101010101010",
    ),
}


def verify_code(words, n, deletions):
    """Verify the construction by literal enumeration of kept positions."""
    if any(len(word) != n or set(word) - {"0", "1"} for word in words):
        raise ValueError("Codewords must be binary and have the declared length.")
    choices = tuple(combinations(range(n), n - deletions))
    seen = set()
    for word in words:
        ball = {"".join(word[i] for i in keep) for keep in choices}
        if not ball.isdisjoint(seen):
            raise ValueError(f"Codeword {word} shares an output with another codeword.")
        seen.update(ball)


def deletion_balls(n, k):
    """Yield a bitset of all length-k subsequences for each n-bit input.

    The index of a set bit is the integer encoding of one subsequence.
    table[j][w] corresponds to a suffix word w and j kept symbols.
    """
    table = [[1]]
    for width in range(1, n + 1):
        half = 1 << (width - 1)
        next_table = [[1] * (half * 2)]
        for j in range(1, min(width, k) + 1):
            prior_short = table[j - 1]
            prior_same = table[j] if j < len(table) else [0] * half
            offset_for_leading_one = 1 << (j - 1)
            next_table.append(
                [drop | keep for drop, keep in zip(prior_same, prior_short)]
                + [drop | (keep << offset_for_leading_one)
                   for drop, keep in zip(prior_same, prior_short)]
            )
        table = next_table
    return table[k]


def set_bits(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


def compatible_neighbors(balls, universe_size):
    """Connect two candidate codewords precisely when their balls are disjoint."""
    owners = [0] * universe_size
    for i, ball in enumerate(balls):
        for output in set_bits(ball):
            owners[output] |= 1 << i
    full = (1 << len(balls)) - 1
    neighbors = []
    for ball in balls:
        conflicts = 0
        for output in set_bits(ball):
            conflicts |= owners[output]
        neighbors.append(full ^ conflicts)
    return neighbors


def has_clique(neighbors, order):
    """Decide whether the graph has a clique of the requested order."""
    visited = 0

    def search(available, need):
        nonlocal visited
        visited += 1
        if available.bit_count() < need:
            return False
        if need == 1:
            return True

        # Each class is an independent set. Any prefix of the resulting
        # vertex order has clique number at most its largest color index.
        colors = []
        uncolored = available
        color = 0
        while uncolored:
            color += 1
            remaining = uncolored
            while remaining:
                bit = remaining & -remaining
                vertex = bit.bit_length() - 1
                colors.append((bit, vertex, color))
                uncolored ^= bit
                remaining &= ~(neighbors[vertex] | bit)

        for bit, vertex, color in reversed(colors):
            if color < need:
                return False
            if search(available & neighbors[vertex], need - 1):
                return True
            available ^= bit
        return False

    result = search((1 << len(neighbors)) - 1, order)
    return result, visited


def verify_optimum(n, deletions):
    words = CODES[n, deletions]
    verify_code(words, n, deletions)

    universe_size = 1 << (n - deletions)
    extremes = 1 | (1 << (universe_size - 1))
    # An optimum includes both constant words. Every residual ball avoids
    # their two outputs. Equal nonempty balls can contribute at most one word.
    balls = sorted({ball for ball in deletion_balls(n, n - deletions)
                    if not ball & extremes})
    initial_neighbors = compatible_neighbors(balls, universe_size)
    ordering = sorted(range(len(balls)),
                      key=lambda i: initial_neighbors[i].bit_count(), reverse=True)
    neighbors = compatible_neighbors([balls[i] for i in ordering], universe_size)
    # A code with one more word would need len(words) + 1 - 2 residual words.
    larger, visited = has_clique(neighbors, len(words) - 1)
    if larger:
        raise ValueError("The claimed optimum is smaller than a feasible code.")
    return len(words), len(balls), visited


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--case", nargs=2, type=int, metavar=("LENGTH", "DELETIONS"))
    args = parser.parse_args()
    cases = [tuple(args.case)] if args.case else CODES
    for n, deletions in cases:
        started = perf_counter()
        size, vertices, visited = verify_optimum(n, deletions)
        print(f"M_{deletions}({n}) = {size}; {vertices} distinct residual balls; "
              f"{visited} recursive calls; {perf_counter() - started:.2f} s", flush=True)


if __name__ == "__main__":
    main()
