"""Exact binary two-deletion audit for block length eight. Standard library only."""

from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path


def deletion_outputs(word):
    return {
        "".join(word[i] for i in retained)
        for retained in combinations(range(len(word)), len(word) - 2)
    }


def lcs_length(left, right):
    previous = [0] * (len(right) + 1)
    for x in left:
        current = [0]
        for j, y in enumerate(right, 1):
            if x == y:
                current.append(previous[j - 1] + 1)
            else:
                current.append(max(previous[j], current[-1]))
        previous = current
    return previous[-1]


def enumerate_independent_sets(compatible):
    size = len(compatible)
    counts = [1] + [0] * size
    largest = []
    prefix = []

    def visit(candidates):
        nonlocal largest
        while candidates:
            bit = candidates & -candidates
            candidates ^= bit
            v = bit.bit_length() - 1
            prefix.append(v)
            counts[len(prefix)] += 1
            if len(prefix) > len(largest):
                largest = prefix.copy()
            # Remaining vertices exceed v and already fit every earlier choice.
            visit(candidates & compatible[v])
            prefix.pop()

    visit((1 << size) - 1)
    return counts, largest


def main():
    words = [format(v, "08b") for v in range(256)]
    outputs = [deletion_outputs(word) for word in words]
    compatible = [0] * len(words)
    conflicts = []
    checked_pairs = 0
    for u, v in combinations(range(len(words)), 2):
        shared = not outputs[u].isdisjoint(outputs[v])
        lcs = lcs_length(words[u], words[v])
        if shared != (lcs >= 6):
            raise ValueError(f"criteria disagree for {u}, {v}: {shared=}, {lcs=}")
        checked_pairs += 1
        if shared:
            conflicts.append((u, v))
        else:
            compatible[u] |= 1 << v
            compatible[v] |= 1 << u

    edge_bytes = "".join(f"{u}\t{v}\n" for u, v in conflicts).encode("ascii")
    Path(__file__).with_name("edges.tsv").write_bytes(edge_bytes)
    counts, witness = enumerate_independent_sets(compatible)
    checks = []
    for u, v in combinations(witness, 2):
        lcs = lcs_length(words[u], words[v])
        overlap = len(outputs[u] & outputs[v])
        if lcs >= 6 or overlap:
            raise ValueError(f"invalid witness: {u}, {v}")
        checks.append({"pair": [u, v], "lcs": lcs, "shared_outputs": overlap})

    report = {
        "vertex_id": "0 through 255 in ascending order; format(id, '08b')",
        "vertices": len(words),
        "unordered_pairs_checked_with_both_criteria": checked_pairs,
        "criteria_disagreements": 0,
        "conflict_edges": len(conflicts),
        "edge_encoding": "ASCII, sorted u<TAB>v<LF>, u < v, no header",
        "edges_sha256": sha256(edge_bytes).hexdigest(),
        "independent_sets_by_size_0_through_8": counts[:9],
        "independent_sets_of_size_above_8": sum(counts[9:]),
        "maximum": len(witness),
        "witness_ids": witness,
        "witness_words": [words[v] for v in witness],
        "witness_pair_checks": checks,
    }
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
