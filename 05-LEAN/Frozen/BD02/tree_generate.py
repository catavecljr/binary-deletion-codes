"""Emit ordinary kernel proofs of the frozen search's deterministic colouring.

Each colour pass restarts at blocked=0. Across each slice, check the output
lists *and* the exact blocked mask given to the next slice.
"""
import argparse
from pathlib import Path

from tree_nodes import emit, literal, pool_expr, read_trace, vertices

NS = "BinaryDeletion.Frozen.BD02.NodeChunks.LayerData"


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


def join_proofs(body, pieces, operation):
    level = pieces
    while len(level) > 1:
        following = []
        for i in range(0, len(level)-1, 2):
            start, _, a = level[i]
            _, end, b = level[i+1]
            name = f"join{start}_{end}"
            body.append(f"private def {name} := {operation} {a} {b}")
            following.append((start, end, name))
        if len(level) % 2:
            following.append(level[-1])
        level = following
    return level[0][2]


def iv(mask, width):
    return f"(vertexInterval {hex(mask)} 0 {width})"


def render_boundary(body, label, mask, width):
    """Transport only the exterior pool or retained branch list to its public encoding.
    An all-ones or all-zeros run is certified by one bounded-mask equality.
    Right association retains every long range symbolically, even at the root.
    """
    pos = 0
    segs = []
    while pos < width:
        v = (mask >> pos) & 1
        value = (mask >> pos) if not v else (~mask >> pos)
        size = min(width-pos, (value & -value).bit_length()-1) if value else width-pos
        nm = f"{label}Run{pos}"
        out = f"List.range' {pos} {size}" if v else "[]"
        certificate = f"interval_{'ones' if v else 'zeros'} (by decide +kernel)"
        if v and size < 5 and mask != (1 << width) - 1:
            # pool_expr renders runs of at most four vertices as list literals.
            # Convert just this short run, leaving all long ranges symbolic.
            out = literal(range(pos, pos + size))
            certificate = (f"(interval_ones (mask := {hex(mask)}) (start := {pos}) "
                           f"(count := {size}) (by decide +kernel)).trans "
                           f"(show List.range' {pos} {size} = {out} by decide +kernel)")
        body.append(f"private theorem {nm} : vertexInterval {hex(mask)} {pos} {size} = {out} := "
                    f"{certificate}")
        segs.append((nm, v))
        pos += size
    proof = segs[-1][0]
    for idx in reversed(range(len(segs)-1)):
        nm = f"{label}Tail{idx}"
        body.append(f"private def {nm} := interval_join_eq {segs[idx][0]} {proof}")
        proof = nm
    # Source range and append terms have exactly the same long runs on both sides.
    body.append(f"private theorem {label} : {iv(mask,width)} = {ls(mask,width)} := by")
    body.append(f"  simpa only [Nat.reduceAdd, List.append_assoc, List.cons_append, List.nil_append, List.append_nil, List.range_eq_range'] using {proof}")


def split_pass(directory, name, rows, pool, basis, theorem, modules, root_slice, block_slices):
    width = len(rows)
    chunks = []
    blocked = picked = deferred = 0
    for start in range(0, width, root_slice):
        end = min(start + root_slice, width)
        active = pool & (((1 << (end-start))-1) << start)
        before = blocked
        for v in vertices(active):
            bit = 1 << v
            if blocked & bit:
                deferred |= bit
            else:
                picked |= bit
                blocked |= rows[v]
        chunks.append((start,end,before,blocked))
    common = name + "Masks"
    tag = name.removeprefix("FrozenLayer")
    masks = [tag + role for role in ("Input", "Keep", "Defer")]
    source(directory,common,[basis],[f"def {ident} : Nat := {hex(m)}"
        for ident,m in zip(masks,(pool,picked,deferred))])
    modules.append(common)

    def scan(start,end,before,after):
        args = " ".join(f"(vertexInterval {m} {start} {end-start})" for m in masks)
        return f"Scan rowAtRank {hex(before)} {hex(after)} {args}"

    level = []
    for offset in range(0,len(chunks),block_slices):
        group = name + "Block" + str(offset)
        part = chunks[offset:offset+block_slices]
        body, pieces = [], []
        for start,end,before,after in part:
            ident = f"step{start}"
            body += [f"private theorem {ident} : {scan(start,end,before,after)} := by",
                     "  constructor <;> decide +kernel"]
            pieces.append((start,end,ident))
        merged = join_proofs(body,pieces,"Scan.joinIntervals")
        first, last = part[0], part[-1]
        ident = "scan"+group
        body.append(f"theorem {ident} : {scan(first[0],last[1],first[2],last[3])} := {merged}")
        source(directory,group,[common],body)
        modules.append(group)
        level.append((first[0],last[1],first[2],last[3],ident,group))
    stage = 0
    while len(level)>1:
        following=[]
        for offset in range(0,len(level),8):
            part=level[offset:offset+8]
            if len(part)==1:
                following.append(part[0])
                continue
            group = f"{name}Join{stage}At{offset}"
            body=[]
            merged=join_proofs(body,[(x[0],x[1],x[4]) for x in part],"Scan.joinIntervals")
            first,last=part[0],part[-1]
            ident="scan"+group
            body.append(f"theorem {ident} : {scan(first[0],last[1],first[2],last[3])} := {merged}")
            source(directory,group,[x[5] for x in part],body)
            modules.append(group)
            following.append((first[0],last[1],first[2],last[3],ident,group))
        level=following
        stage+=1
    root=level[0]
    body=[f"theorem {theorem} : layer rowAtRank 0 {iv(pool,width)} ="
          f" ({iv(picked,width)}, {iv(deferred,width)}) := {root[4]}.result",
          f"#print axioms {theorem}"]
    source(directory,name,[root[5]],body)
    return picked,deferred


def root_finish(body, tag, node, residual, groups, lemmas, width):
    k=node.need-1
    render_boundary(body,"poolBinding",residual,width)
    pool=iv(residual,width)
    zero=f"show {iv(0,width)} = [] from interval_zeros (by decide +kernel)"
    remaining=residual
    if tag=="Order":
        for j in range(k,len(groups)):
            render_boundary(body,f"chosenBinding{j}",groups[j],width)
        vertices_str=literal([v for v,_,_ in node.children])
        classes="["+ ",".join(iv(g,width) for g in groups)+"]"
        body += [f"theorem order0 : branchOrder rowAtRank {k} {ls(residual,width)} = some {vertices_str} := by",
                 f"  have colours : layers rowAtRank {residual.bit_count()} {pool} = some {classes} := by"]
        for j,(lemma,g) in enumerate(zip(lemmas,groups)):
            witness=(remaining & -remaining).bit_length()-1
            body += [f"    apply prependLayer (fuel := {residual.bit_count()-j-1})",
                     f"      (interval_nonempty (i := {witness}) (by decide) (by decide +kernel)) {lemma}"]
            remaining ^= g
        body += [f"    rewrite [{zero}]", "    rfl",
                 f"  have size : ({ls(residual,width)} : List Nat).length = {residual.bit_count()} := by",
                 "    simp only [List.length_range, List.length_range', List.length_append, List.length_cons, List.length_nil] <;> decide",
                 "  rewrite [branchOrder, size, ← poolBinding, colours]"]
        if len(groups)>k:
            body.append("  rewrite ["+", ".join(f"chosenBinding{j}" for j in range(k,len(groups)))+"]")
        body += ["  decide +kernel","#print axioms order0"]
    else:
        body += [f"theorem stop0 : cutoff rowAtRank {k} {ls(residual,width)} = true := by",
                 "  rewrite [← poolBinding]"]
        body += [f"  apply prependCutoff {q}" for q in lemmas]
        body += [f"  rewrite [{zero}]", "  exact cutoffEmpty _ _","#print axioms stop0"]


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
    if ix == 0:
        body = []
        root_finish(body,tag,node,residual,groups,lemmas,width)
    elif tag == "Order":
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


def prove_root_visits(directory, rows, node, basis, modules):
    """Keep the wide root's filter and removal equalities out of the final join."""
    width = len(rows)
    parent = node.pool
    dependencies = []
    for i, (v, child, rest) in enumerate(node.children):
        name = f"FrozenLayerRootVisit{i}"
        body = []
        render_boundary(body, "parentEncoding", parent, width)
        render_boundary(body, "childEncoding", child.pool, width)
        render_boundary(body, "restEncoding", rest, width)
        body += [
            f"theorem rootVisit{i}Filter : {ls(parent,width)}.filter "
            f"(fun j => (rowAtRank {v}).testBit j) = {ls(child.pool,width)} := by",
            f"  have row : rowAtRank {v} = {hex(rows[v])} := by decide +kernel",
            "  rw [← parentEncoding, ← childEncoding, row, vertexInterval_filter_mask] <;> rfl",
            f"theorem rootVisit{i}Erase : {ls(parent,width)}.filter (fun j => j != {v}) = {ls(rest,width)} := by",
            f"  rw [← parentEncoding, ← restEncoding, vertexInterval_erase _ {v} _ _ "
            "(by decide +kernel)] <;> rfl",
        ]
        source(directory, name, [basis], body)
        modules.append(name)
        dependencies.append(name)
        parent = rest
    return dependencies


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, help="generated and compiled BD-02 inputs")
    args = parser.parse_args()
    directory = args.directory.resolve()
    width = 2508
    stride = (width + 7) // 8
    certs = Path(__file__).resolve().parents[3] / "03-VERIFIER/original/DC/certificate"
    data = (certs / "no_clique_tree_12_4.bin").read_bytes()
    raw = (directory / "FrozenBD02OrderedRows.bin").read_bytes()
    if len(raw) != stride * width or len(data) != 75:
        raise ValueError("invalid ranked graph or frozen tree length")
    rows = [int.from_bytes(raw[i:i + stride], "little") for i in range(0, len(raw), stride)]
    if any(row >> width for row in rows):
        raise ValueError("ranked row has nonzero padding bits")
    nodes = read_trace(rows, data, 5)
    basis = "FrozenLayerBasis"
    source(directory, basis, ["BinaryDeletionFormalization.FrozenLayerChunks", "FrozenBD02GraphInputs"], [])
    modules = [basis]
    for n in nodes:
        prefix = "FrozenNodeChunksBD02"
        dependencies = [prefix + str(child.start) for _, child, _ in n.children]
        if n.tag == 1:
            rest = n.children[-1][2] if n.children else n.pool
            for tag, pool in [("Order", n.pool), ("Stop", rest)]:
                dependencies.append(prove_colours(directory, rows, n, pool, 64, basis, tag,
                                                  modules, root_slice=16, block_slices=8))
            if n.start == 0:
                dependencies.extend(prove_root_visits(directory, rows, n, basis, modules))
        name = prefix + ("All" if n.start == 0 else str(n.start))
        with (directory / (name + ".lean")).open("w", encoding="utf8", newline="\n") as out:
            for module in dependencies:
                print("import " + module, file=out)
            emit(out, n, width, len(data))
        modules.append(name)
    (directory / "layer-modules.txt").write_text("\n".join(modules) + "\n", encoding="utf8", newline="\n")
    print(f"tree_nodes={len(nodes)} bytes={len(data)} rows={width} modules={len(modules)}", flush=True)


if __name__ == "__main__":
    main()
