"""Emit kernel-checkable subtree receipts on the pinned BD-04 bytes and ranked rows.

The Python traversal supplies candidate cursors, pools, and child ordering. The
generated Lean declarations check each against FrozenTree.node and FrozenTree.visits.
"""
import argparse
from dataclasses import dataclass, field
from pathlib import Path

from bind_bd04 import references


@dataclass
class Trace:
    start: int
    need: int
    pool: int
    tag: int
    finish: int = 0
    children: list = field(default_factory=list)


def vertices(mask):
    while mask:
        bit = mask & -mask
        yield bit.bit_length() - 1
        mask ^= bit


def branch_order(rows, pool, need):
    classes = []
    remaining = pool
    while remaining:
        eligible = remaining
        current = []
        while eligible:
            bit = eligible & -eligible
            v = bit.bit_length() - 1
            current.append(v)
            eligible &= ~(bit | rows[v])
            remaining ^= bit
        classes.append(current)
    if not classes or need < 2:
        raise ValueError("branch has no terminal colour cutoff")
    return [v for group in reversed(classes[need-1:]) for v in reversed(group)]


def read_trace(rows, data, target):
    cursor = 0
    postorder = []

    def visit(pool, need):
        nonlocal cursor
        if cursor >= len(data) or need == 0:
            raise ValueError(f"truncated tree or target zero at {cursor}")
        n = Trace(cursor, need, pool, data[cursor])
        cursor += 1
        if pool.bit_count() < need:
            if n.tag != 0:
                raise ValueError(f"expected cardinality leaf at {n.start}")
        else:
            if n.tag != 1:
                raise ValueError(f"expected branch at {n.start}")
            for v in branch_order(rows, pool, need):
                child = visit(pool & rows[v], need - 1)
                pool ^= 1 << v
                n.children.append((v, child, pool))
        n.finish = cursor
        postorder.append(n)
        return n

    visit((1 << len(rows)) - 1, target)
    if cursor != len(data):
        raise ValueError(f"unused bytes: {cursor}/{len(data)}")
    return postorder


def literal(values):
    return "[" + ", ".join(map(str, values)) + "]"


def pool_expr(mask, width):
    if mask == (1 << width) - 1:
        return f"List.range {width}"
    # Compress long contiguous runs. The Lean equality at each edge still
    # checks exactly the same list that FrozenTree.visits filters.
    nums = list(vertices(mask))
    terms, singles = [], []
    i = 0
    while i < len(nums):
        end = i + 1
        while end < len(nums) and nums[end] == nums[end-1] + 1:
            end += 1
        if end-i >= 5:
            if singles:
                terms.append(literal(singles))
                singles = []
            terms.append(f"List.range' {nums[i]} {end-i}")
        else:
            singles.extend(nums[i:end])
        i = end
    if singles:
        terms.append(literal(singles))
    return " ++ ".join(terms) or "[]"


def emit(f, nodes, width, count, mode, fixture, checked_layers=False, single=None,
         checked_root_visits=False):
    def line(s=""):
        print(s, file=f)

    line("import BinaryDeletionFormalization.FrozenNodeChunks")
    if not fixture:
        line("import FrozenBD04Inputs")
        line("import FrozenBD04GraphInputs")
    line()
    line("open BinaryDeletion.FrozenTree BinaryDeletion.FrozenTree.Chunks")
    line("namespace BinaryDeletion.Frozen.BD04.NodeChunks")
    line("set_option maxRecDepth 200000")
    line("set_option maxHeartbeats 0")
    if fixture:
        line("private def rowAtRank (v : Nat) : Nat := (#[4,8,9,6,64,128,144,96] : Array Nat)[v]?.getD 0")
        line("private def frozenBytes : Array UInt8 := #[1,1,1]")
    else:
        line("private abbrev frozenBytes := treeBytes.data")
    root = nodes[-1]
    selected = nodes if single is None else [single]
    if mode == "leaf":
        selected = [min((n for n in nodes if not n.children), key=lambda n: n.pool.bit_count())]
    if mode == "root-order":
        selected = [root]

    for n in selected:
        ix = n.start
        pool = f"p{ix}"
        visibility = "" if single is not None else "private "
        line(f"{visibility}def {pool} : List Nat := {pool_expr(n.pool, width)}")
        ids = [v for v, _, _ in n.children]
        k = n.need - 1
        if n.tag == 1:
            proof = f"LayerData.order{ix}" if checked_layers else "by decide +kernel"
            line(f"theorem order{ix} : branchOrder rowAtRank {k} {pool} = some {literal(ids)} := {proof}")
        if mode == "root-order":
            line(f"#print axioms order{ix}")
            break
        if n.tag == 1:
            parents = [pool]
            for i, (_, _, remain) in enumerate(n.children, start=1):
                left = f"left{ix}_{i}"
                line(f"private def {left} : List Nat := {pool_expr(remain, width)}")
                parents.append(left)
            total = len(n.children)
            vis = f"visits rowAtRank (node rowAtRank frozenBytes {k}) (cutoff rowAtRank {k})"
            line(f"private theorem vs{ix}_{total} : {vis} [] {parents[-1]} {n.finish} = some {n.finish} := by")
            line("  apply endVisits")
            line(f"  exact LayerData.stop{ix}" if checked_layers else "  decide +kernel")
            for i in reversed(range(total)):
                _, child, _ = n.children[i]
                line(f"private theorem vs{ix}_{i} : {vis} {literal(ids[i:])} {parents[i]} {child.start} = some {n.finish} := by")
                line(f"  apply stepVisit (childPool := p{child.start}) (restPool := {parents[i+1]}) (next := {child.finish})")
                if checked_root_visits and n.start == 0:
                    line(f"  · exact LayerData.rootVisit{i}Filter")
                else:
                    line("  · decide +kernel")
                line(f"  · exact node{child.start}")
                if checked_root_visits and n.start == 0:
                    line(f"  · exact LayerData.rootVisit{i}Erase")
                else:
                    line("  · decide +kernel")
                line(f"  · exact vs{ix}_{i+1}")
        line(f"theorem node{ix} : node rowAtRank frozenBytes {n.need} {pool} {ix} = some {n.finish} := by")
        if n.tag == 0:
            line("  apply cardNode <;> decide +kernel")
        else:
            line(f"  apply branchNode (vertices := {literal(ids)})")
            line("  · decide +kernel")
            line("  · decide +kernel")
            line("  · decide +kernel")
            line(f"  · exact order{ix}")
            line(f"  · exact vs{ix}_0")
        if mode == "leaf":
            line(f"#check node{ix}")
            line(f"#print axioms node{ix}")
    if mode == "all" and (single is None or single.start == root.start):
        original = "frozenBytes" if fixture else "treeBytes.data"
        line(f"theorem consumes : replayIndexed rowAtRank {width} {root.need} {original} = some {count} := by")
        line(f"  apply complete node{root.start}")
        line("  decide +kernel")
        line("#check consumes")
        line("#print axioms consumes")
    line("end BinaryDeletion.Frozen.BD04.NodeChunks")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="directory containing the generated input modules")
    parser.add_argument("--mode", choices=("all", "leaf", "root-order"), default="all")
    parser.add_argument("--fixture", action="store_true", help="generate the small two-path graph test instead")
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    if args.fixture:
        rows, data, target = [4, 8, 9, 6, 64, 128, 144, 96], bytes([1, 1, 1]), 3
    else:
        width = 9438
        stride = (width + 7) // 8
        payload = (args.output / "FrozenBD04OrderedRows.bin").read_bytes()
        if len(payload) != width * stride:
            raise ValueError("ranked row file has the wrong size")
        rows = [int.from_bytes(payload[i:i+stride], "little") for i in range(0, len(payload), stride)]
        if any(r >> width for r in rows):
            raise ValueError("ranked row has nonzero padding bits")
        data = references()["no_clique_tree_14_5.bin"]
        target = 5
    nodes = read_trace(rows, data, target)
    label = "Fixture" if args.fixture else "BD04"
    dest = args.output / f"FrozenNodeChunks{label}{args.mode.title().replace('-', '')}.lean"
    with dest.open("w", encoding="utf-8", newline="\n") as output:
        emit(output, nodes, len(rows), len(data), args.mode, args.fixture)
    print(f"generated={dest.name} nodes={len(nodes)} bytes={len(data)} mode={args.mode}")


if __name__ == "__main__":
    main()
