"""Check exported no-clique proof trees against a reconstructed graph."""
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


def check_tree(adjacency, target, tree):
    cursor = 0
    nodes = 0
    card_leaves = 0
    branch_nodes = 0

    def visit(available, need):
        nonlocal cursor, nodes, card_leaves, branch_nodes
        if cursor >= len(tree):
            raise AssertionError("proof tree ended before the search state was discharged")
        tag = tree[cursor]
        cursor += 1
        nodes += 1

        if available.bit_count() < need:
            if tag != 0:
                raise AssertionError("expected cardinality-prune leaf")
            card_leaves += 1
            return

        if tag != 1:
            raise AssertionError("expected branch node")
        branch_nodes += 1
        schedule = greedy_color_schedule(available, adjacency)
        stopped_by_color = False
        for bit, vertex, color_bound in reversed(schedule):
            if color_bound < need:
                stopped_by_color = True
                break
            visit(available & adjacency[vertex], need - 1)
            available ^= bit
        if not stopped_by_color:
            raise AssertionError("branch node lacks a valid final colour prune")

    visit((1 << len(adjacency)) - 1, target)
    if cursor != len(tree):
        raise AssertionError(f"unused proof-tree bytes: consumed {cursor} of {len(tree)}")
    return {
        "nodes_checked": nodes,
        "cardinality_prune_leaves": card_leaves,
        "branch_nodes": branch_nodes,
        "bytes_consumed": cursor,
    }


def verify_case(n, t):
    kept = n - t
    metadata_path = ROOT / "certificate" / f"proof_tree_{n}_{t}.json"
    metadata = json.loads(metadata_path.read_text(encoding="utf-8"))
    balls_path = ROOT / "certificate" / metadata["files"]["candidate_balls"]
    tree_path = ROOT / "certificate" / metadata["files"]["proof_tree"]
    balls_bytes = balls_path.read_bytes()
    tree = tree_path.read_bytes()

    ball_width = ((1 << kept) + 7) // 8
    if len(balls_bytes) % ball_width:
        raise AssertionError("candidate-ball file has a truncated record")
    exported_balls = [
        int.from_bytes(balls_bytes[i:i + ball_width], "little")
        for i in range(0, len(balls_bytes), ball_width)
    ]
    direct_balls = generate_candidate_balls(n, kept)
    if exported_balls != direct_balls:
        raise AssertionError("exported candidate balls differ from direct enumeration")

    expected_ball_hash = hashlib.sha256(balls_bytes).hexdigest()
    if expected_ball_hash != metadata["candidate_balls"]["sha256"]:
        raise AssertionError("candidate-ball SHA-256 mismatch")
    if hashlib.sha256(tree).hexdigest() != metadata["proof_tree"]["sha256"]:
        raise AssertionError("proof-tree SHA-256 mismatch")

    witness = verify_witness(CODES[n, t], n, t)
    if witness["witness_sha256"] != metadata["witness_check"]["witness_sha256"]:
        raise AssertionError("witness hash mismatch")

    adjacency = build_compatibility_graph(exported_balls, kept)
    graph = graph_fingerprint(exported_balls, adjacency, kept)
    if graph != metadata["graph"]:
        raise AssertionError("reconstructed graph fingerprint mismatch")

    ordered_adjacency = reorder_graph(adjacency)
    proof_stats = check_tree(ordered_adjacency, len(CODES[n, t]) - 1, tree)
    if proof_stats["nodes_checked"] != metadata["proof_tree"]["nodes"]:
        raise AssertionError("proof-tree node count mismatch")

    result = {
        "n": n, "t": t,
        "witness": "PASS",
        "candidate_ball_completeness": "PASS",
        "graph_fingerprint": "PASS",
        "no_clique_proof_tree": "PASS",
        **proof_stats,
    }
    print(
        f"PASS ({n},{t}) balls={len(exported_balls)} "
        f"tree_nodes={proof_stats['nodes_checked']} bytes={len(tree)}",
        flush=True,
    )
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--case", nargs=2, type=int, metavar=("N", "T"))
    args = parser.parse_args()
    cases = [tuple(args.case)] if args.case else list(CODES)
    results = [verify_case(n, t) for n, t in cases]
    output = ROOT / "certificate" / "proof_tree_check_results.json"
    output.write_text(json.dumps(results, indent=2) + "\n", encoding="utf-8")
    print(f"CHECK_RESULTS_WRITTEN {output}", flush=True)


if __name__ == "__main__":
    main()
