"""Emit ordinary kernel proofs of the frozen search's deterministic colouring.

Each colour pass restarts at blocked=0. Across each slice, check the output
lists *and* the exact blocked mask given to the next slice.
"""
import argparse
from pathlib import Path

from FrozenNodeChunks import emit, literal, pool_expr, read_trace, vertices
from bind_bd04 import references

NS = "BinaryDeletion.Frozen.BD04.NodeChunks.LayerData"


def ls(mask, width):
    return "(" + pool_expr(mask, width) + ")"


def source(directory, name, imports, body):
    file = directory / (name + ".lean")
    text = ["import " + imp for imp in imports]
    text += ["", "open BinaryDeletion.FrozenTree BinaryDeletion.FrozenTree.Chunks",
             "namespace " + NS, "set_option maxRecDepth 200000",
             "set_option maxHeartbeats 0", *body, "end " + NS]
    file.write_text("\n".join(text) + "\n", encoding="utf8", newline="\n")


def colour_chunks(rows, pool, depth):
    """Yield blocked masks and the accepted and deferred vertices of this scan."""
    indices = list(vertices(pool))
    blocked = 0
    for offset in range(0, len(indices), depth):
        before = blocked
        keep, defer, part = 0, 0, 0
        for v in indices[offset:offset + depth]:
            bit = 1 << v
            part |= bit
            if bit & blocked:
                defer |= bit
            else:
                keep |= bit
                blocked |= rows[v]
        yield before, blocked, part, keep, defer


def emit_pass(directory, name, rows, pool, size, basis, theorem):
    chunks = list(colour_chunks(rows, pool, size))
    width = len(rows)
    picked = sum(c[3] for c in chunks)
    left = sum(c[4] for c in chunks)
    if not picked:
        raise ValueError("colour pass made no progress")
    end = len(chunks)
    body = [f"private def p{end} : List Nat := []", f"private def a{end} : List Nat := []",
            f"private def b{end} : List Nat := []",
            f"private theorem h{end} : layer rowAtRank {hex(chunks[-1][1])} p{end} = (a{end}, b{end}) := rfl"]
    for i in reversed(range(end)):
        before, blocked, part, a, b = chunks[i]
        for prefix, mask in (("p", part), ("a", a), ("b", b)):
            body += [f"private def {prefix}Slice{i} : List Nat := {ls(mask,width)}",
                     f"private def {prefix}{i} := {prefix}Slice{i} ++ {prefix}{i+1}"]
        body += [f"private theorem h{i} : layer rowAtRank {hex(before)} p{i} = (a{i}, b{i}) := by",
                 f"  apply joinSlices (after := {hex(blocked)}) (xs := pSlice{i}) (ys := p{i+1})",
                 f"    (a := aSlice{i}) (b := bSlice{i}) (c := a{i+1}) (d := b{i+1})",
                 "  · decide +kernel", "  · decide +kernel", f"  · exact h{i+1}"]
    body += [f"theorem {theorem} : layer rowAtRank 0 {ls(pool,width)} = ({ls(picked,width)}, {ls(left,width)}) := by",
             f"  rw [show {ls(pool,width)} = p0 by decide +kernel, h0] <;> decide +kernel"]
    source(directory, name, [basis], body)
    return picked, left


def join_proofs(body, pieces):
    """Combine Scan witnesses in a balanced tree, sharing the exact blocked boundaries."""
    level = pieces
    while len(level) > 1:
        following = []
        for i in range(0, len(level) - 1, 2):
            start, _, a = level[i]
            _, end, b = level[i+1]
            name = f"join{start}_{end}"
            body.append(f"private def {name} := Scan.join {a} {b}")
            following.append((start, end, name))
        if len(level) % 2:
            following.append(level[-1])
        level = following
    return level[0][2]


def split_pass(directory, name, rows, pool, basis, theorem, modules, root_slice, block_slices):
    chunks = list(colour_chunks(rows, pool, root_slice))
    width = len(rows)
    group_proofs, imports = [], []
    for start in range(0, len(chunks), block_slices):
        group = name + "Block" + str(start)
        imports.append(group)
        body, pieces = [], []
        for i in range(start, min(start + block_slices, len(chunks))):
            before, after, part, keep, defer = chunks[i]
            helper = f"step{i}"
            body += [f"private theorem {helper} : Scan rowAtRank {hex(before)} {hex(after)}"
                     f" {ls(part,width)} {ls(keep,width)} {ls(defer,width)} := by",
                     "  constructor <;> decide +kernel"]
            pieces.append((i,i+1,helper))
        merged = join_proofs(body, pieces)
        first, last = pieces[0][0], pieces[-1][1]
        visible = f"scan{group}"
        part, keep, defer = (sum(c[index] for c in chunks[first:last]) for index in (2,3,4))
        body.append(f"theorem {visible} : Scan rowAtRank {hex(chunks[first][0])} {hex(chunks[last-1][1])}"
                    f" {ls(part,width)} {ls(keep,width)} {ls(defer,width)} := {merged}")
        source(directory, group, [basis], body)
        modules.append(group)
        group_proofs.append((first,last,visible))
    body = []
    merged = join_proofs(body, group_proofs)
    picked, left = (sum(c[index] for c in chunks) for index in (3,4))
    body += [f"theorem {theorem} : layer rowAtRank 0 {ls(pool,width)} ="
             f" ({ls(picked,width)}, {ls(left,width)}) := {merged}.result",
             f"#print axioms {theorem}"]
    source(directory, name, imports, body)
    return picked, left


def prove_colours(directory, rows, node, residual, size, basis, tag, modules, root_slice, block_slices):
    width = len(rows)
    ix = node.start
    name = f"FrozenLayer{tag}{ix}"
    pool = residual
    groups, lemmas, passes = [], [], []
    while pool:
        j = len(groups)
        module = name + "Pass" + str(j)
        lemma = f"scan{tag}{ix}_{j}"
        if ix == 0:
            kept, pool = split_pass(directory,module,rows,pool,basis,lemma,modules,root_slice,block_slices)
        else:
            kept, pool = emit_pass(directory,module,rows,pool,size,basis,lemma)
        modules.append(module)
        passes.append(module)
        groups.append(kept)
        lemmas.append(lemma)
    k = node.need - 1
    if tag == "Order":
        children = literal([v for v, _, _ in node.children])
        groups_expr = "[" + ",".join(ls(g,width) for g in groups) + "]"
        body = [f"theorem order{ix} : branchOrder rowAtRank {k} {ls(residual,width)} = some {children} := by",
                f"  have colours : layers rowAtRank {residual.bit_count()} {ls(residual,width)} = some {groups_expr} := by"]
        for j, lemma in enumerate(lemmas):
            body += [f"    apply prependLayer (fuel := {residual.bit_count()-j-1}) (by decide +kernel) {lemma}"]
        body += ["    rfl",
                 f"  rw [branchOrder, show ({ls(residual,width)} : List Nat).length = {residual.bit_count()} by decide +kernel, colours] <;> decide +kernel", f"#print axioms order{ix}"]
    else:
        if len(groups) > k:
            raise ValueError("invalid terminal colour cutoff")
        body = [f"theorem stop{ix} : cutoff rowAtRank {k} {ls(residual,width)} = true := by"]
        body += [f"  apply prependCutoff {lemma}" for lemma in lemmas]
        body += ["  exact cutoffEmpty _ _", f"#print axioms stop{ix}"]
    source(directory,name,passes or [basis],body)
    modules.append(name)
    return name


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("directory",type=Path)
    p.add_argument("--fixture",action="store_true")
    p.add_argument("--mode",choices=("root","all"),default="root")
    p.add_argument("--slice",type=int,default=64)
    p.add_argument("--root-slice", type=int, default=16)
    p.add_argument("--block-slices", type=int, default=8)
    args=p.parse_args()
    directory=args.directory.resolve()
    if min(args.slice,args.root_slice,args.block_slices) <= 0:
        p.error("slice must be positive")
    directory.mkdir(parents=True,exist_ok=True)
    if args.fixture:
        rows, data, target = [4,8,9,6,64,128,144,96], bytes([1,1,1]), 3
        source(directory, "FrozenLayerBasis", ["BinaryDeletionFormalization.FrozenLayerChunks"],
               ["def rowAtRank (v : Nat) : Nat := (#[4,8,9,6,64,128,144,96] : Array Nat)[v]?.getD 0"])
    else:
        width = 9438
        stride = (width+7)//8
        data = references()["no_clique_tree_14_5.bin"]
        raw = (directory/"FrozenBD04OrderedRows.bin").read_bytes()
        if len(raw) != stride * width:
            raise ValueError("invalid ranked graph file length")
        rows = [int.from_bytes(raw[i:i+stride],"little") for i in range(0,len(raw),stride)]
        target = 5
        source(directory, "FrozenLayerBasis", ["BinaryDeletionFormalization.FrozenLayerChunks","FrozenBD04GraphInputs"], [])
    nodes = read_trace(rows,data,target)
    modules = ["FrozenLayerBasis"]
    selected = nodes if args.mode == "all" else nodes[-1:]
    prefix = "FrozenNodeChunks" + ("Fixture" if args.fixture else "BD04")
    root = nodes[-1]
    root_modules = []
    for n in selected:
        start = len(modules)
        dependencies = [prefix + str(v.start) for _, v, _ in n.children]
        if n.tag == 1:
            dependencies.append(prove_colours(directory,rows,n,n.pool,args.slice,"FrozenLayerBasis","Order",modules,args.root_slice,args.block_slices))
            rest = n.children[-1][2] if n.children else n.pool
            dependencies.append(prove_colours(directory,rows,n,rest,args.slice,"FrozenLayerBasis","Stop",modules,args.root_slice,args.block_slices))
        if n is root:
            root_modules = modules[start:]
            del modules[start:]
        if args.mode == "all":
            name = prefix + ("All" if n.start == 0 else str(n.start))
            with (directory/(name+".lean")).open("w",encoding="utf8",newline="\n") as out:
                for module in dependencies:
                    print("import " + module,file=out)
                emit(out,nodes,len(rows),len(data),"all",args.fixture,checked_layers=True,single=n)
            modules.append(name)
    modules[1:1] = root_modules
    (directory/"layer-modules.txt").write_text("\n".join(modules)+"\n",encoding="utf8",newline="\n")
    print(f"mode={args.mode} slice={args.slice} nodes={len(selected)} modules={len(modules)}",flush=True)


if __name__ == "__main__":
    main()
