"""Replay the exact n=2t+4 binary cases from their full deletion balls."""

from argparse import ArgumentParser
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path


EXPECTED_SIZES = {(12, 4): 6, (14, 5): 6, (16, 6): 5}


def bit_indices(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


def residual_balls(n, t):
    """Build subsequences by prepending one bit, keeping the n-t layer."""
    retained = n - t
    min_weight, max_weight = t + 1, retained - 1

    def visit(word, length, weight, layers):
        if weight > max_weight or weight + n - length < min_weight:
            return
        if length == n:
            yield word, layers[retained]
            return
        next_length = length + 1
        for bit in (0, 1):
            next_layers = [1]
            for size in range(1, min(retained, next_length) + 1):
                skipping = layers[size] if size < len(layers) else 0
                taking = layers[size - 1] << (bit << (size - 1))
                next_layers.append(skipping | taking)
            yield from visit(word | (bit << length), next_length, weight + bit, next_layers)

    return sorted(visit(0, 0, 0, [1]))


def position_ball(word, n, retained):
    """Independent fixed-position enumeration, with no bit-layer recurrence."""
    ball = 0
    for indices in combinations(range(n - 1, -1, -1), retained):
        subsequence = 0
        for index in indices:
            subsequence = (subsequence << 1) | ((word >> index) & 1)
        ball |= 1 << subsequence
    return ball


def forward_graph(balls, retained):
    """Each output posts every vertex containing it. Union gives conflicts."""
    count = len(balls)
    width = (count + 7) // 8
    postings = [bytearray(width) for _ in range(1 << retained)]
    for vertex, (_, ball) in enumerate(balls):
        offset, bit = divmod(vertex, 8)
        for output in bit_indices(ball):
            postings[output][offset] |= 1 << bit
    posting_masks = [int.from_bytes(posting, "little") for posting in postings]
    universe = (1 << count) - 1
    for vertex, (_, ball) in enumerate(balls):
        conflicts = 0
        for output in bit_indices(ball):
            conflicts |= posting_masks[output]
        yield (universe ^ conflicts) & (universe << (vertex + 1))


def clique(graph, candidates, size):
    """Visit each clique in increasing vertex order. Return the first witness."""
    if size == 0:
        return ()
    while candidates.bit_count() >= size:
        bit = candidates & -candidates
        vertex = bit.bit_length() - 1
        candidates ^= bit
        rest = clique(graph, candidates & graph[vertex], size - 1)
        if rest is not None:
            return (vertex, *rest)
    return None


def replay(n, t, size):
    retained = n - t
    balls = residual_balls(n, t)
    if len(balls) != sum(t + 1 <= word.bit_count() < retained for word in range(1 << n)):
        raise ValueError("Residual candidate count mismatch")
    for index in range(0, len(balls), max(1, len(balls) // 32)):
        word, ball = balls[index]
        if ball != position_ball(word, n, retained):
            raise ValueError(f"Position enumeration mismatch on {word:0{n}b}")

    graph = list(forward_graph(balls, retained))
    all_vertices = (1 << len(balls)) - 1
    witness = clique(graph, all_vertices, size - 2)
    if witness is None:
        raise ValueError(f"No lower-bound witness of size {size}")
    forbidden = clique(graph, all_vertices, size - 1)
    if forbidden is not None:
        raise ValueError(f"Upper bound falsified by {[balls[i][0] for i in forbidden]}")

    code = [0, (1 << n) - 1, *(balls[i][0] for i in witness)]
    used = 0
    for word in code:
        ball = position_ball(word, n, retained)
        if ball & used:
            raise ValueError("Constructed witness has intersecting balls")
        used |= ball

    width = (len(balls) + 7) // 8
    digest = sha256()
    for row in graph:
        digest.update(row.to_bytes(width, "little"))
    return {
        "n": n,
        "t": t,
        "retained_length": retained,
        "vertices": len(balls),
        "forward_edges": sum(row.bit_count() for row in graph),
        "forward_rows_sha256": digest.hexdigest(),
        "excluded_clique_size": size - 1,
        "maximum_code_size": size,
        "codewords": sorted(f"{word:0{n}b}" for word in code),
    }


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--n", type=int, choices=(12, 14, 16), default=16)
    parser.add_argument("--all", action="store_true", help="Also replay the two v1 baseline cases.")
    parser.add_argument("--expected", type=Path, help="Check against the saved deterministic receipt.")
    args = parser.parse_args()
    results = [
        replay(n, t, size)
        for (n, t), size in EXPECTED_SIZES.items()
        if args.all or n == args.n
    ]
    if args.expected:
        saved = json.loads(args.expected.read_text(encoding="utf-8"))["results"]
        if results != [case for case in saved if args.all or case["n"] == args.n]:
            raise SystemExit("Replay results differ from the saved receipt.")
    print(json.dumps({"results": results}, indent=2))


if __name__ == "__main__":
    main()
