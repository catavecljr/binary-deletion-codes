
"""Independently verify the five witnesses and archived no-clique certificates."""
import argparse
import hashlib
from itertools import combinations, product
import json
from math import comb
from pathlib import Path
from time import perf_counter

ROOT = Path(__file__).resolve().parents[2]
CERTIFICATES = ROOT / "03-VERIFIER/original/DC/certificate"
CODEWORDS = ROOT / "02-CONSTRUCTIONS/CODEWORDS.json"
EXPECTED = [(12, 3, 12), (12, 4, 6), (13, 4, 7), (14, 5, 6), (15, 5, 7)]


def require(condition, message):
    if not condition:
        raise ValueError(message)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def ball(word, length):
    return {"".join(kept) for kept in combinations(word, length)}


def lcs_length(left, right):
    previous = [0] * (len(right) + 1)
    for symbol in left:
        current = [0]
        for j, other in enumerate(right, 1):
            current.append(previous[j - 1] + 1 if symbol == other
                           else max(previous[j], current[-1]))
        previous = current
    return previous[-1]


def witness(words, n, t, maximum):
    require(len(set(words)) == len(words) == maximum, "incorrect witness cardinality or duplicate")
    require(all(len(w) == n and set(w) <= set("01") for w in words), "malformed word")
    k = n - t
    outputs = [ball(word, k) for word in words]
    require(all(a.isdisjoint(b) for a, b in combinations(outputs, 2)), "output collision")
    max_lcs = max(lcs_length(a, b) for a, b in combinations(words, 2))
    require(max_lcs < k, "LCS collision")
    return {
        "words": words, "position_combinations_per_word": comb(n, k),
        "ball_sizes": [len(outputs_for_word) for outputs_for_word in outputs],
        "max_pairwise_lcs": max_lcs,
    }


def half_words(length):
    for symbols in product("01", repeat=length):
        word = "".join(symbols)
        subsequences = [frozenset(int(s or "0", 2) for s in ball(word, j))
                        for j in range(length + 1)]
        yield word.count("1"), subsequences


def regenerate(n, k):
    # Each kept-position choice splits uniquely between the two fixed halves.
    left_len = n // 2
    right_len = n - left_len
    splits = range(max(0, k - right_len), min(k, left_len) + 1)
    left = list(half_words(left_len))
    right = list(half_words(right_len))
    masks = set()
    for ones_left, left_outputs in left:
        for ones_right, right_outputs in right:
            ones = ones_left + ones_right
            if not n - k < ones < k:
                continue
            mask = 0
            for m in splits:
                tail_len = k - m
                for a, b in product(left_outputs[m], right_outputs[tail_len]):
                    mask |= 1 << ((a << tail_len) | b)
            masks.add(mask)
    return sorted(masks)


def bits(mask):
    while mask:
        bit = mask & -mask
        yield bit
        mask -= bit


def graph(balls, k):
    incident = [0] * (1 << k)
    for index, outputs in enumerate(balls):
        for output in bits(outputs):
            incident[output.bit_length() - 1] |= 1 << index

    vertices = (1 << len(balls)) - 1
    adjacency = []
    for outputs in balls:
        neighbors = vertices
        for output in bits(outputs):
            neighbors &= ~incident[output.bit_length() - 1]
        adjacency.append(neighbors)
    return adjacency


def check_tree(adjacency, target, tree):
    cursor = 0

    def check(pool, need):
        nonlocal cursor
        require(need > 0 and cursor < len(tree), "found a clique or truncated tree")
        tag = tree[cursor]
        cursor += 1
        if pool.bit_count() < need:
            require(tag == 0, "wrong cardinality leaf")
            return
        require(tag == 1, "illegal tag at branch")

        classes = []
        remaining = pool
        while remaining:
            members = remaining
            layer = []
            while members:
                b = members & -members
                row = adjacency[b.bit_length() - 1]
                layer.append((b, row))
                members &= ~(b | row)
                remaining -= b
            classes.append(layer)

        require(need > 1, "nonempty candidate pool at target one")
        for layer in reversed(classes[need - 1:]):
            for bit, row in reversed(layer):
                check(pool & row, need - 1)
                pool -= bit

    check((1 << len(adjacency)) - 1, target)
    require(cursor == len(tree), "trailing tree bytes")
    return cursor


def audit(entry, n, t, maximum):
    start = perf_counter()
    k = n - t
    require(2 * k > n, "constant-word normalization precondition failed")
    require((entry["n"], entry["t"], entry["target"]) == (n, t, maximum), "wrong case metadata")
    words = entry["codewords"]
    result = {"n": n, "t": t, "exact_computational_optimum": maximum,
              "witness": witness(words, n, t, maximum)}
    balls = regenerate(n, k)
    width = ((1 << k) + 7) // 8
    serialized = b"".join(value.to_bytes(width, "little") for value in balls)
    saved_balls = (CERTIFICATES / f"balls_{n}_{t}.bin").read_bytes()
    require(serialized == saved_balls, "candidate universe differs from archive")

    adjacency = graph(balls, k)
    width = (len(balls) + 7) // 8
    adj_hash = sha(b"".join(row.to_bytes(width, "little") for row in adjacency))
    order = sorted(range(len(balls)), key=lambda i: (-adjacency[i].bit_count(), i))
    ordered_graph = graph([balls[i] for i in order], k)
    tree = (CERTIFICATES / f"no_clique_tree_{n}_{t}.bin").read_bytes()
    meta = json.loads((CERTIFICATES / f"proof_tree_{n}_{t}.json").read_text(encoding="utf-8"))
    require(sha(tree) == meta["proof_tree"]["sha256"], "tree SHA-256 mismatch")
    require(sha(serialized) == meta["candidate_balls"]["sha256"], "ball SHA-256 mismatch")
    require(adj_hash == meta["graph"]["adjacency_sha256"], "adjacency SHA-256 mismatch")
    nodes = check_tree(ordered_graph, maximum - 1, tree)
    require(nodes == meta["proof_tree"]["nodes"], "metadata node count mismatch")
    result.update(vertices=len(balls), edges=sum(row.bit_count() for row in adjacency) // 2,
                  forbidden_clique=maximum - 1, proof_nodes=nodes,
                  candidate_sha256=sha(serialized), adjacency_sha256=adj_hash, tree_sha256=sha(tree),
                  elapsed_seconds=round(perf_counter() - start, 3))
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--case", nargs=2, type=int)
    opt = parser.parse_args()
    entries = json.loads(CODEWORDS.read_text(encoding="utf-8"))["cases"]
    require(len(entries) == len(EXPECTED), "wrong number of witness entries")
    results = [audit(entry, n, t, target) for entry, (n, t, target) in zip(entries, EXPECTED)
               if opt.case is None or tuple(opt.case) == (n, t)]
    require(bool(results), "unsupported case")
    print(json.dumps(results, indent=2), flush=True)

