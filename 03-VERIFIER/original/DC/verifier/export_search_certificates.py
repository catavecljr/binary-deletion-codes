"""Export compact binary no-clique proof trees and candidate-ball bitsets."""
import argparse
import hashlib
import json
from pathlib import Path

from verify_deletion_optima import (
    CODES,
    build_compatibility_graph,
    generate_candidate_balls,
    greedy_color_schedule,
    graph_fingerprint,
    verify_witness,
)

ROOT = Path(__file__).resolve().parents[1]


def build_tree(adjacency, target):
    output = bytearray()
    stats = {"nodes": 0, "cardinality_prunes": 0, "branch_nodes": 0}

    def visit(available, need):
        stats["nodes"] += 1
        if available.bit_count() < need:
            output.append(0)  # cardinality-prune leaf
            stats["cardinality_prunes"] += 1
            return

        schedule = greedy_color_schedule(available, adjacency)
        output.append(1)  # branch node; children are implied by schedule
        stats["branch_nodes"] += 1
        stopped_by_color = False
        for bit, vertex, color_bound in reversed(schedule):
            if color_bound < need:
                stopped_by_color = True
                break
            visit(available & adjacency[vertex], need - 1)
            available ^= bit
        if not stopped_by_color:
            raise AssertionError("no-clique tree did not terminate by a valid color bound")

    visit((1 << len(adjacency)) - 1, target)
    return bytes(output), stats


def reorder_graph(adjacency):
    order = sorted(
        range(len(adjacency)),
        key=lambda i: adjacency[i].bit_count(),
        reverse=True,
    )
    old_to_new = [0] * len(order)
    for new, old in enumerate(order):
        old_to_new[old] = new
    reordered = [0] * len(order)
    for new, old in enumerate(order):
        row = adjacency[old]
        new_row = 0
        while row:
            low = row & -row
            old_neighbor = low.bit_length() - 1
            new_row |= 1 << old_to_new[old_neighbor]
            row ^= low
        reordered[new] = new_row
    return reordered


def export_case(n, t):
    words = CODES[n, t]
    witness = verify_witness(words, n, t)
    kept = n - t
    balls = generate_candidate_balls(n, kept)
    adjacency = build_compatibility_graph(balls, kept)
    graph = graph_fingerprint(balls, adjacency, kept)
    ordered_adjacency = reorder_graph(adjacency)

    tree, tree_stats = build_tree(ordered_adjacency, len(words) - 1)
    if tree_stats["nodes"] == 0:
        raise AssertionError("empty proof tree")

    ball_width = ((1 << kept) + 7) // 8
    balls_bytes = b"".join(ball.to_bytes(ball_width, "little") for ball in balls)

    cert_dir = ROOT / "certificate"
    cert_dir.mkdir(parents=True, exist_ok=True)
    balls_path = cert_dir / f"balls_{n}_{t}.bin"
    tree_path = cert_dir / f"no_clique_tree_{n}_{t}.bin"
    balls_path.write_bytes(balls_bytes)
    tree_path.write_bytes(tree)

    metadata = {
        "schema": "binary-deletion-code-proof-tree-v1",
        "parameters": {"n": n, "t": t, "kept": kept},
        "claimed_optimum": len(words),
        "target_clique_size": len(words) - 1,
        "witness": list(words),
        "witness_check": witness,
        "graph": graph,
        "proof_tree": {
            "encoding": "prefix tree: 0=cardinality-prune; 1=branch; child count is recomputed from deterministic reverse greedy-colour schedule",
            "nodes": tree_stats["nodes"],
            **tree_stats,
            "bytes": len(tree),
            "sha256": hashlib.sha256(tree).hexdigest(),
        },
        "candidate_balls": {
            "encoding": f"{ball_width}-byte little-endian bitset per sorted distinct ball",
            "bytes": len(balls_bytes),
            "sha256": hashlib.sha256(balls_bytes).hexdigest(),
        },
        "files": {
            "candidate_balls": balls_path.name,
            "proof_tree": tree_path.name,
        },
        "status": "EXPORTED; Lean kernel checking is a separate pending step",
    }
    meta_path = cert_dir / f"proof_tree_{n}_{t}.json"
    meta_path.write_text(json.dumps(metadata, indent=2) + "\n", encoding="utf-8")
    print(
        f"EXPORTED ({n},{t}) balls={len(balls)} tree_nodes={tree_stats['nodes']} "
        f"tree_bytes={len(tree)} tree_sha256={metadata['proof_tree']['sha256']}",
        flush=True,
    )
    return metadata


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--case", nargs=2, type=int, metavar=("N", "T"))
    args = parser.parse_args()
    cases = [tuple(args.case)] if args.case else list(CODES)
    for n, t in cases:
        if (n, t) not in CODES:
            raise SystemExit(f"unsupported case {(n, t)}")
        export_case(n, t)


if __name__ == "__main__":
    main()
