#!/usr/bin/env python3
"""Independent exact verifier for five binary deletion-code optima.

This implementation deliberately uses direct combinations of retained positions
and Python integer bitsets. It does not import or reuse the submitted verifier.
Only the Python standard library is required.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import platform
import sys
import time
from itertools import combinations
from pathlib import Path

CODES = {
    (12, 3): (
        "000000000000", "111111111111", "000000001111",
        "000011111111", "111100000000", "111111110000",
        "000011110000", "111100001111", "001100001100",
        "100010010101", "110011110011", "010101101110",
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


def set_bits(mask: int):
    """Yield indices of set bits in increasing order."""
    while mask:
        low = mask & -mask
        yield low.bit_length() - 1
        mask ^= low


def word_tuple(word: int, n: int) -> tuple[int, ...]:
    """Return the n bits in transmission order (most significant first)."""
    return tuple((word >> (n - 1 - i)) & 1 for i in range(n))


def deletion_ball_mask(word: int, n: int, kept: int) -> int:
    """Encode all distinct kept-length subsequences as a bitset.

    Bit index j represents the kept word whose binary integer value is j.
    This is a direct combinations-based implementation, not the recurrence
    used by the submitted verifier.
    """
    bits = word_tuple(word, n)
    mask = 0
    for positions in combinations(range(n), kept):
        output = 0
        for position in positions:
            output = (output << 1) | bits[position]
        mask |= 1 << output
    return mask


def witness_ball(word: str, kept: int) -> set[str]:
    return {
        "".join(word[i] for i in positions)
        for positions in combinations(range(len(word)), kept)
    }


def verify_witness(words: tuple[str, ...], n: int, deletions: int) -> dict:
    kept = n - deletions
    if len(words) != len(set(words)):
        raise AssertionError("witness contains duplicate codewords")
    if any(len(w) != n or set(w) - {"0", "1"} for w in words):
        raise AssertionError("witness contains a malformed codeword")
    if "0" * n not in words or "1" * n not in words:
        raise AssertionError("witness must contain both constant words")

    seen: set[str] = set()
    total_outputs = 0
    for word in words:
        ball = witness_ball(word, kept)
        if seen.intersection(ball):
            raise AssertionError(f"overlapping deletion ball at {word}")
        seen.update(ball)
        total_outputs += len(ball)
    return {
        "code_size": len(words),
        "minimum_deletion_output_length": kept,
        "distinct_outputs_total": total_outputs,
        "witness_sha256": hashlib.sha256(
            ("\n".join(words) + "\n").encode("ascii")
        ).hexdigest(),
    }


def generate_candidate_balls(n: int, kept: int) -> list[int]:
    """Generate every distinct residual deletion ball avoiding 0^k and 1^k."""
    universe = 1 << kept
    forbidden_outputs = 1 | (1 << (universe - 1))
    balls: set[int] = set()
    for word in range(1 << n):
        ball = deletion_ball_mask(word, n, kept)
        if not (ball & forbidden_outputs):
            balls.add(ball)
    return sorted(balls)


def build_compatibility_graph(balls: list[int], kept: int):
    """Return adjacency bitsets; vertices are distinct residual balls."""
    vertex_count = len(balls)
    universe = 1 << kept
    owners = [0] * universe
    for vertex, ball in enumerate(balls):
        owner_bit = 1 << vertex
        for output in set_bits(ball):
            owners[output] |= owner_bit

    full = (1 << vertex_count) - 1
    adjacency: list[int] = []
    for ball in balls:
        conflicts = 0
        for output in set_bits(ball):
            conflicts |= owners[output]
        adjacency.append(full ^ conflicts)

    if any((adjacency[i] >> i) & 1 for i in range(vertex_count)):
        raise AssertionError("compatibility graph unexpectedly has a self-loop")
    return adjacency


def graph_fingerprint(balls: list[int], adjacency: list[int], kept: int) -> dict:
    vertex_count = len(balls)
    ball_width = ((1 << kept) + 7) // 8
    adjacency_width = (vertex_count + 7) // 8
    ball_hash = hashlib.sha256()
    adjacency_hash = hashlib.sha256()
    for ball in balls:
        ball_hash.update(ball.to_bytes(ball_width, "little"))
    directed_edges = 0
    for row in adjacency:
        adjacency_hash.update(row.to_bytes(adjacency_width, "little"))
        directed_edges += row.bit_count()
    if directed_edges % 2:
        raise AssertionError("undirected graph has an odd directed-edge count")
    return {
        "vertices": vertex_count,
        "edges": directed_edges // 2,
        "balls_sha256": ball_hash.hexdigest(),
        "adjacency_sha256": adjacency_hash.hexdigest(),
        "ball_encoding": f"{ball_width}-byte little-endian bitset per ball",
        "adjacency_encoding": f"{adjacency_width}-byte little-endian bitset per row",
    }


def greedy_color_schedule(available: int, adjacency: list[int]):
    """Partition candidates into independent color classes deterministically."""
    schedule = []
    uncolored = available
    color = 0
    while uncolored:
        color += 1
        independent = uncolored
        while independent:
            low = independent & -independent
            vertex = low.bit_length() - 1
            schedule.append((low, vertex, color))
            uncolored ^= low
            independent &= ~(low | adjacency[vertex])
    return schedule


def has_clique(adjacency: list[int], target: int) -> tuple[bool, dict]:
    """Exact branch-and-bound clique decision with a greedy-color upper bound."""
    visited = 0
    cardinality_prunes = 0
    coloring_prunes = 0
    maximum_depth = 0

    def search(available: int, need: int, depth: int) -> bool:
        nonlocal visited, cardinality_prunes, coloring_prunes, maximum_depth
        visited += 1
        maximum_depth = max(maximum_depth, depth)
        if need == 0:
            return True
        if available.bit_count() < need:
            cardinality_prunes += 1
            return False

        schedule = greedy_color_schedule(available, adjacency)
        for bit, vertex, color_bound in reversed(schedule):
            if color_bound < need:
                coloring_prunes += 1
                return False
            if search(available & adjacency[vertex], need - 1, depth + 1):
                return True
            available ^= bit
        return False

    found = search((1 << len(adjacency)) - 1, target, 0)
    return found, {
        "target_clique_size": target,
        "clique_found": found,
        "recursive_calls": visited,
        "cardinality_prunes": cardinality_prunes,
        "coloring_prunes": coloring_prunes,
        "maximum_recursion_depth": maximum_depth,
        "search": "reverse greedy-color schedule; exact branch on each possible last vertex",
    }


def verify_case(n: int, deletions: int) -> dict:
    started = time.perf_counter()
    words = CODES[n, deletions]
    witness = verify_witness(words, n, deletions)
    kept = n - deletions

    print(f"CASE {n}/{deletions}: witness PASS", flush=True)
    print("STAGE candidate deletion balls", flush=True)
    balls = generate_candidate_balls(n, kept)
    print(f"STAGE candidate balls complete: {len(balls)}", flush=True)
    adjacency = build_compatibility_graph(balls, kept)
    print("STAGE compatibility graph complete", flush=True)
    graph = graph_fingerprint(balls, adjacency, kept)
    print("STAGE graph fingerprints complete", flush=True)

    # Put high-degree vertices first. This is only a graph permutation.
    order = sorted(
        range(len(adjacency)),
        key=lambda i: adjacency[i].bit_count(),
        reverse=True,
    )
    reordered = [0] * len(order)
    old_to_new = [0] * len(order)
    for new, old in enumerate(order):
        old_to_new[old] = new
    for new, old in enumerate(order):
        row = adjacency[old]
        new_row = 0
        for old_neighbor in set_bits(row):
            new_row |= 1 << old_to_new[old_neighbor]
        reordered[new] = new_row

    # With 0^n and 1^n fixed, an improvement by one codeword is
    # equivalent to a clique of size |witness|-1 among residual balls.
    found, search = has_clique(reordered, len(words) - 1)
    if found:
        raise AssertionError(
            f"M_{deletions}({n}) is not {len(words)}: larger clique found"
        )

    result = {
        "parameters": {"n": n, "deletions": deletions, "kept": kept},
        "claimed_optimum": len(words),
        "witness": list(words),
        "witness_check": witness,
        "candidate_graph": graph,
        "upper_bound_search": search,
        "elapsed_seconds": round(time.perf_counter() - started, 6),
        "verdict": "PASS",
    }
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--case", nargs=2, type=int, metavar=("N", "T"))
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    cases = [tuple(args.case)] if args.case else list(CODES)
    results = []
    for n, t in cases:
        if (n, t) not in CODES:
            raise SystemExit(f"unsupported case {(n, t)}")
        result = verify_case(n, t)
        results.append(result)
        print(
            f"PASS M_{t}({n})={result['claimed_optimum']} | "
            f"vertices={result['candidate_graph']['vertices']} | "
            f"edges={result['candidate_graph']['edges']} | "
            f"calls={result['upper_bound_search']['recursive_calls']} | "
            f"adj_sha256={result['candidate_graph']['adjacency_sha256']}",
            flush=True,
        )

    if args.output:
        payload = {
            "schema": "binary-deletion-code-computation-certificate-v1",
            "python": sys.version,
            "platform": platform.platform(),
            "method": "direct kept-position combinations + exact compatibility-graph clique search",
            "cases": results,
        }
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(
            json.dumps(payload, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )
        print(f"CERTIFICATE_WRITTEN {args.output}", flush=True)


if __name__ == "__main__":
    main()
