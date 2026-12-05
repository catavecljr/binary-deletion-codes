"""Emit kernel-checkable subtree receipts on the pinned BD-02 bytes and ranked rows.

The Python traversal supplies candidate cursors, pools, and child ordering. The
generated Lean declarations check each against FrozenTree.node and FrozenTree.visits.
"""
from dataclasses import dataclass, field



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


def emit(f, n, width, count):
    def line(s=""):
        print(s, file=f)

    line("import BinaryDeletionFormalization.FrozenNodeChunks")
    line("import FrozenBD02Inputs")
    line("import FrozenBD02GraphInputs")
    line()
    line("open BinaryDeletion.FrozenTree BinaryDeletion.FrozenTree.Chunks")
    line("namespace BinaryDeletion.Frozen.BD02.NodeChunks")
    line("set_option maxRecDepth 200000")
    line("set_option maxHeartbeats 0")
    line("private abbrev frozenBytes := treeBytes.data")
    ix = n.start
    pool = f"p{ix}"
    line(f"def {pool} : List Nat := {pool_expr(n.pool, width)}")
    ids = [v for v, _, _ in n.children]
    k = n.need - 1
    if n.tag == 1:
        proof = f"LayerData.order{ix}"
        line(f"theorem order{ix} : branchOrder rowAtRank {k} {pool} = some {literal(ids)} := {proof}")
        parents = [pool]
        for i, (_, _, remain) in enumerate(n.children, start=1):
            left = f"left{ix}_{i}"
            line(f"private def {left} : List Nat := {pool_expr(remain, width)}")
            parents.append(left)
        total = len(n.children)
        vis = f"visits rowAtRank (node rowAtRank frozenBytes {k}) (cutoff rowAtRank {k})"
        line(f"private theorem vs{ix}_{total} : {vis} [] {parents[-1]} {n.finish} = some {n.finish} := by")
        line("  apply endVisits")
        line(f"  exact LayerData.stop{ix}")
        for i in reversed(range(total)):
            _, child, _ = n.children[i]
            line(f"private theorem vs{ix}_{i} : {vis} {literal(ids[i:])} {parents[i]} {child.start} = some {n.finish} := by")
            line(f"  apply stepVisit (childPool := p{child.start}) (restPool := {parents[i+1]}) (next := {child.finish})")
            if n.start == 0:
                line(f"  · exact LayerData.rootVisit{i}Filter")
            else:
                line("  · decide +kernel")
            line(f"  · exact node{child.start}")
            if n.start == 0:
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
    if n.start == 0:
        line(f"theorem consumes : replayIndexed rowAtRank {width} {n.need} treeBytes.data = some {count} := by")
        line(f"  apply complete node{ix}")
        line("  decide +kernel")
        line("#check consumes")
        line("#print axioms consumes")
    line("end BinaryDeletion.Frozen.BD02.NodeChunks")
