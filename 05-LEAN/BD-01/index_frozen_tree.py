"""Index BD-01 root children in frozen traversal order for matching Lean receipts."""

import argparse
import csv
from hashlib import sha256
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
DC = Path("03-VERIFIER/original/DC")
FREEZE = "13f2aa36b5cafde4ed13be43c37e7df21061eb8e"
sys.path.insert(0, str(ROOT / DC / "verifier"))
from check_search_certificate import reorder_graph
from verify_deletion_optima import (
    build_compatibility_graph,
    generate_candidate_balls,
    greedy_color_schedule,
)


def frozen_bytes(name, size):
    path = DC / "certificate" / name
    spec = f"{FREEZE}:{path.as_posix()}"
    oid = subprocess.check_output(["git", "rev-parse", spec], cwd=ROOT, text=True).strip()
    raw = subprocess.check_output(["git", "cat-file", "blob", oid], cwd=ROOT)
    if len(raw) != size or raw != (ROOT / path).read_bytes():
        raise ValueError(f"{name} differs from the expected frozen input")
    print(f"{name} freeze={FREEZE} blob={oid} bytes={size} sha256={sha256(raw).hexdigest()}")
    return raw


def root_intervals(rows, tree):
    intervals = []
    cursor = 0

    def visit(pool, need):
        nonlocal cursor
        if need == 0 or cursor == len(tree):
            raise ValueError(f"clique reached or truncated input at offset {cursor}")
        tag = tree[cursor]
        cursor += 1
        if pool.bit_count() < need:
            if tag != 0:
                raise ValueError(f"expected cardinality leaf at offset {cursor - 1}")
            return
        if tag != 1:
            raise ValueError(f"expected branch at offset {cursor - 1}")
        for bit, vertex, bound in reversed(greedy_color_schedule(pool, rows)):
            if bound < need:
                return
            start = cursor
            child = pool & rows[vertex]
            visit(child, need - 1)
            if need == 11:
                intervals.append((len(intervals) + 1, vertex, hex(child), start, cursor))
            pool ^= bit
        raise ValueError(f"missing final colour prune at offset {cursor}")

    visit((1 << len(rows)) - 1, 11)
    if cursor != len(tree):
        raise ValueError(f"consumed {cursor} of {len(tree)} bytes")
    return intervals


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output_csv", type=Path)
    args = parser.parse_args()
    raw = frozen_bytes("balls_12_3.bin", 223872)
    tree = frozen_bytes("no_clique_tree_12_3.bin", 1990243)
    balls = generate_candidate_balls(12, 9)
    if b"".join(b.to_bytes(64, "little") for b in balls) != raw:
        raise ValueError("regenerated candidates differ from the frozen file")
    rows = reorder_graph(build_compatibility_graph(balls, 9))
    intervals = root_intervals(rows, tree)
    with args.output_csv.open("w", encoding="utf-8", newline="") as out:
        writer = csv.writer(out)
        writer.writerow(["branch_1based", "rank_0based", "child_pool_hex", "start", "end_exclusive"])
        writer.writerows(intervals)
    # Check landmarks from the collaborator's local receipts (Issue #2).
    if (len(intervals), intervals[0][3], intervals[-1][4]) != (1462, 1, len(tree)):
        raise ValueError("root coverage differs from the handoff")
    for ordinal, expected_end in [(1, 1238), (18, 21440), (30, 44562)]:
        end = intervals[ordinal - 1][4]
        print(f"first {ordinal} branches: [1,{end})")
        if end != expected_end:
            raise ValueError(f"handoff expected branch {ordinal} to end at {expected_end}")
    print(f"Python replay: root tag plus {len(intervals)} children, {len(tree)} bytes consumed")


if __name__ == "__main__":
    main()
