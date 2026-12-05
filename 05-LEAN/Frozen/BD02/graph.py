"""Emit untrusted BD-02 graph literals and independent kernel-checkable row proofs.

graph-inputs.txt, graph-blocks.txt and graph-final.txt list Lean modules in build
order. Blocks are independent after the inputs have been built. The graph,
rank, and run-length witnesses are checked against the actual frozen mask terms.
"""
import argparse
import hashlib
import importlib.util
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
CERTS = ROOT / "03-VERIFIER/original/DC/certificate"
NS = "BinaryDeletion.Frozen.BD02"
SIZE = 2508
OUTPUTS = 256
STRIDE = (SIZE + 7) // 8
CHUNK = 32
COMMON = "FrozenBD02FullGraphInputs"
FINAL = "FrozenBD02FullGraph"



def accessor(name, values):
    """Keep each kernel numeral array small and make indexing independent of other rows."""
    names = []
    for first in range(0, len(values), CHUNK):
        ident = f"{name}Part{first // CHUNK}"
        names.append(ident)
        nums = ",\n  ".join(hex(v) for v in values[first:first + CHUNK])
        yield f"private def {ident} : Array Nat := #[\n  {nums}]"
    chunks = ",\n  ".join(names)
    yield f"private def {name}Parts : Array (Array Nat) := #[\n  {chunks}]"
    yield f"""def {name} (i : Nat) : Nat :=
  let chunk := {name}Parts[i / {CHUNK}]?.getD #[]
  chunk[i % {CHUNK}]?.getD 0"""


def packed(numbers):
    if len(numbers) == 1:
        return f"(.leaf {hex(numbers[0])})"
    half = len(numbers)//2
    return f"(.branch {packed(numbers[:half])} {packed(numbers[half:])})"


def window_proofs(label, predicate, length):
    """Prove all requested cells in batches, then dispatch a symbolic index."""
    boundaries = list(range(0, length, 16))
    result = []
    for first in boundaries:
        count = min(16, length-first)
        result += [f"private theorem {label}{first} : window {predicate} {first} {count} = true := by decide +kernel"]
    result += [f"theorem {label}All (i : Nat) (hi : i < {length}) : {predicate} i = true := by"]
    # Each negative branch of by_cases adds a lower bound for the next bucket.
    for first in boundaries[:-1]:
        end = first + 16
        result += [f"  by_cases h{end} : i < {end}",
                   f"  · exact windowAt {label}{first} (by omega) (by omega)"]
    result += [f"  exact windowAt {label}{boundaries[-1]} (by omega) (by omega)"]
    return result


def emit(folder, name, imports, body):
    path = folder / (name + ".lean")
    prelude = [*(f"import {module}" for module in imports), "", f"namespace {NS}",
               "open CliqueSearch FrozenGraphCertificate FrozenIncidence",
               "set_option maxRecDepth 80000", "set_option maxHeartbeats 0", ""]
    path.write_text("\n".join([*prelude, body, "", f"end {NS}", ""]),
                    encoding="utf-8", newline="\n")


def common(folder, masks, nout, imports):
    n = len(masks)
    owners = [0] * nout
    for rank, mask in enumerate(masks):
        while mask:
            bit = mask & -mask
            owners[bit.bit_length() - 1] |= 1 << rank
            mask ^= bit
    defs = list(accessor("ownerAt", owners))
    defs += [f"""
namespace FullGraph

def window (p : Nat → Bool) (base count : Nat) : Bool :=
  (List.range count).all fun d => p (base+d)

theorem windowAt {{p : Nat → Bool}} {{base count i : Nat}} (ok : window p base count = true)
    (lo : base ≤ i) (hi : i < base + count) : p i = true := by
  change (List.range count).all (fun d => p (base+d)) = true at ok
  have hit := List.all_eq_true.mp ok (i-base) (List.mem_range.mpr (by omega))
  have off : base + (i-base) = i := by omega
  simpa only [off] using hit

structure VertexFacts (i : Nat) : Prop where
  incidence : ∀ o < {nout}, Has (ownerAt o) i ↔ Has (ballAt (rankToIndex i)) o
  outputs : ∃ os : List Nat, checkRow ballAt rankToIndex ownerAt rowAtRank {n} i os = true ∧
    os.all (fun o => decide (o < {nout})) = true
  rank : checkRank rankToIndex indexToRank degreeAtRank {n} i = true

def Interval (first count : Nat) : Prop := ∀ i, first ≤ i → i < first+count → VertexFacts i

theorem join {{first a b : Nat}} (left : Interval first a) (right : Interval (first+a) b) :
    Interval first (a+b) := by
  intro i hlo hhi
  by_cases h : i < first+a
  · exact left i hlo h
  · exact right i (by omega) (by omega)
end FullGraph"""]
    emit(folder, COMMON, ["BinaryDeletionFormalization.FrozenIncidence", *imports], "\n".join(defs))


def block(folder, masks, nout, first, depth):
    width = 1 << depth
    rows = masks[first:first+width]
    count = len(rows)
    n = len(masks)
    name = f"FrozenBD02FullGraphBlock{first:05}"
    ns = f"Block{first:05}"
    output_lists = [str([o for o in range(nout) if mask >> o & 1]) for mask in rows]
    body = [f"namespace FullGraph.{ns}",
            f"private def tree : PackedBallTable {depth} := {packed(rows + [0]*(width-count))}",
            "private def outputs : Array (List Nat) := #[" + ",\n".join(output_lists) + "]",
            f"private def maskOK (k : Nat) := tree.get k == ballAt (rankToIndex ({first} + k))",
            f"private def colOK (o : Nat) := columnBlock (ownerAt o) {first} {depth} == tree.owners o",
            f"""private def rowOK (k : Nat) : Bool :=
  let os := outputs[k]?.getD []
  (checkRow ballAt rankToIndex ownerAt rowAtRank {n} ({first} + k) os &&
    os.all (fun o => decide (o < {nout}))) &&
    checkRank rankToIndex indexToRank degreeAtRank {n} ({first} + k)"""]
    for nameprefix, pred, length in [("mask", "maskOK", count), ("col", "colOK", nout),
                                     ("row", "rowOK", count)]:
        body.extend(window_proofs(nameprefix, pred, length))
    body += [f"""theorem verified : Interval {first} {count} := by
  intro i lo hi
  let k := i - {first}
  have hk : k < {count} := by dsimp [k]; omega
  have eq : {first} + k = i := by dsimp [k]; omega
  have hr := rowAll k hk
  unfold rowOK at hr
  obtain ⟨hcombined, hrank⟩ := Bool.and_eq_true_iff.mp hr
  obtain ⟨hrow, hfit⟩ := Bool.and_eq_true_iff.mp hcombined
  rw [eq] at hrow hrank
  refine ⟨?_, ⟨_, hrow, hfit⟩, hrank⟩
  intro o ho
  have hc : columnBlock (ownerAt o) {first} {depth} = tree.owners o := beq_iff_eq.mp (colAll o ho)
  have hm : tree.get k = ballAt (rankToIndex ({first} + k)) := beq_iff_eq.mp (maskAll k hk)
  rw [← eq, ← hm]
  exact column_block_sound tree hc (by omega)

end FullGraph.{ns}"""]
    emit(folder, name, [COMMON], "\n".join(body))
    return name, (first, count, f"FullGraph.{ns}.verified")


def aggregate(folder, modules, spans, nout):
    body = []
    n = sum(count for _, count, _ in spans)
    while len(spans) > 1:
        new = []
        for a, b in zip(spans[::2], spans[1::2]):
            start, left, decl = a
            split, right, following = b
            assert start + left == split
            name = f"span{start}_{left + right}"
            body += [f"private theorem {name} : FullGraph.Interval {start} {left + right} :=",
                     f"  FullGraph.join (a := {left}) (b := {right}) {decl} {following}"]
            new.append((start, left + right, name))
        if len(spans) % 2:
            new.append(spans[-1])
        spans = new
    body += [f"""private theorem vertex (i : Nat) (hi : i < {n}) : FullGraph.VertexFacts i :=
  {spans[0][2]} i (Nat.zero_le i) hi

theorem frozenRanks : ∀ i < {n}, checkRank rankToIndex indexToRank degreeAtRank {n} i = true :=
  fun i hi => (vertex i hi).rank

theorem frozenCells : ∀ i < {n}, ∀ j < {n},
    (rowAtRank i).testBit j = edge ballAt rankToIndex i j := by
  intro i hi j hj
  obtain ⟨os, ok, fit⟩ := (vertex i hi).outputs
  refine FrozenIncidence.row_sound ok ?_ hj
  intro o ho
  have bound : o < {nout} := of_decide_eq_true (List.all_eq_true.mp fit o ho)
  exact (vertex j hj).incidence o bound

#check frozenCells
#print axioms frozenCells
#check frozenRanks
#print axioms frozenRanks"""]
    emit(folder, FINAL, modules, "\n".join(body))


def runs_of(bits, width):
    """Lengths from the low end, including an initial empty zero run when needed."""
    if not 0 <= bits < (1 << width):
        raise ValueError("out-of-range adjacency bits")
    pos, runs = 0, []
    while bits:
        zero = (bits & -bits).bit_length() - 1
        bits >>= zero
        one = ((bits + 1) & -(bits + 1)).bit_length() - 1
        runs.extend((zero, one))
        bits >>= one
        pos += zero + one
    if pos < width:
        runs.append(width-pos)
    return runs


def graph_inputs(folder):
    blob = (CERTS / "balls_12_4.bin").read_bytes()
    if len(blob) != SIZE * 32 or hashlib.sha256(blob).hexdigest() != (
        "faa0130a7fd1ffaac267eeaaf0da6557b4b05ea414980ef6580a282fe5c79d7a"
    ):
        raise ValueError("wrong frozen BD-02 candidates")
    masks = [int.from_bytes(blob[i:i + 32], "little") for i in range(0, len(blob), 32)]
    spec = importlib.util.spec_from_file_location("audit", ROOT / "03-VERIFIER/independent/audit.py")
    audit = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(audit)
    original = audit.graph(masks, 8)
    original_bytes = b"".join(row.to_bytes(STRIDE, "little") for row in original)
    digest = hashlib.sha256(original_bytes).hexdigest()
    if digest != "5fa192a5b1a52e5d04e06c1b342232b9430512b95ab423f1b95678c0626b944e":
        raise ValueError("original-order graph disagrees with frozen adjacency digest")
    degrees = [row.bit_count() for row in original]
    order = sorted(range(SIZE), key=lambda i: (-degrees[i], i))
    inverse = [0] * SIZE
    for rank, index in enumerate(order):
        inverse[index] = rank
    ranked_masks = [masks[i] for i in order]
    ranked_rows = audit.graph(ranked_masks, 8)
    payload = b"".join(row.to_bytes(STRIDE, "little") for row in ranked_rows)
    (folder / "FrozenBD02OrderedRows.bin").write_bytes(payload)
    declarations = []
    for name, values in [("rankToIndex", order), ("indexToRank", inverse),
                         ("degreeAtRank", [degrees[i] for i in order]), ("rowAtRank", ranked_rows)]:
        declarations.extend(accessor(name, values))
    # This module only contains Nat literals and is also used by the tree replay.
    (folder / "FrozenBD02GraphInputs.lean").write_text(
        "import Init\n\nnamespace " + NS + "\n\n" + "\n\n".join(declarations) +
        "\n\nend " + NS + "\n", encoding="utf-8", newline="\n")
    print(f"vertices={SIZE} edges={sum(degrees) // 2} original_adjacency_sha256={digest} "
          f"ranked_rows_sha256={hashlib.sha256(payload).hexdigest()}")
    return ranked_masks, ranked_rows


def degree_module(folder, name, imports, body):
    (folder / (name + ".lean")).write_text(
        "".join(f"import {m}\n" for m in imports) + f"\nnamespace {NS}\n"
        "open BinaryDeletion.Frozen.Coverage\n"
        "set_option maxRecDepth 64000\nset_option maxHeartbeats 0\n\n" +
        "\n\n".join(body) + f"\n\nend {NS}\n", encoding="utf-8", newline="\n")


def join_degrees(leaves):
    """Assemble contiguous degree spans with a balanced proof term."""
    body = []
    while len(leaves) > 1:
        level = []
        for (start, left, lname), (split, right, rname) in zip(leaves[::2], leaves[1::2]):
            if start + left != split:
                raise ValueError("gap in degree proof coverage")
            size = left + right
            name = f"degreeInterval{start}x{size}"
            body.append(f"private theorem {name} : Span degreePredicate {start} {size} :=\n"
                        f"  span_append (start := {start}) (lenA := {left}) (lenB := {right}) "
                        f"{lname} {rname}")
            level.append((start, size, name))
        if len(leaves) % 2:
            level.append(leaves[-1])
        leaves = level
    return body, leaves[0]


def degrees(folder, rows):
    predicate = "FrozenBD02DegreePredicate"
    degree_module(folder, predicate, ["FrozenBD02GraphInputs",
                  "BinaryDeletionFormalization.FrozenCoverage",
                  "BinaryDeletionFormalization.FrozenDegree"], [f"""
def degreePredicate (i : Nat) : Bool :=
  FrozenGraphCertificate.checkDegree rowAtRank degreeAtRank {SIZE} i

theorem degreeSingle (i : Nat) (runs : List Nat)
    (ok : FrozenDegree.accepts {SIZE} (rowAtRank i) (degreeAtRank i) runs = true) :
    Span degreePredicate i 1 := by
  intro j lo hi
  have eq : j = i := by omega
  subst j
  exact FrozenDegree.degree_of_runs (n := {SIZE}) (row := rowAtRank) (degree := degreeAtRank) ok"""])
    modules = []
    spans = []
    witnesses = [runs_of(bits, SIZE) for bits in rows]
    start = 0
    while start < SIZE:
        end = start + 1
        terms = len(witnesses[start])
        # Isolate dense certificates. Several sparse certificates can share one Lean process.
        while end < SIZE and end - start < 12 and terms + len(witnesses[end]) <= 400:
            terms += len(witnesses[end])
            end += 1
        name = f"FrozenBD02DegreeBlock{start:04d}"
        body = []
        leaves = []
        for i in range(start, end):
            leaf = f"degreeRow{i}"
            body.append(f"private def runs{i} : List Nat := {witnesses[i]}")
            body.append(f"private theorem {leaf} : Span degreePredicate {i} 1 :=\n"
                        f"  degreeSingle {i} runs{i} (by decide +kernel)")
            leaves.append((i, 1, leaf))
        joins, (_, count, root) = join_degrees(leaves)
        fact = f"degreeBlock{start}"
        body.extend(joins)
        body.append(f"theorem {fact} : Span degreePredicate {start} {count} := {root}")
        degree_module(folder, name, [predicate], body)
        modules.append(name)
        spans.append((start, count, fact))
        start = end
    # Final imports share the same checked row objects. Keep each join bounded.
    blocks = modules.copy()
    final = []
    while len(modules) > 8:
        names, joined = [], []
        for offset in range(0, len(modules), 8):
            imports = modules[offset:offset + 8]
            joins, (first, count, root) = join_degrees(spans[offset:offset + 8])
            if len(imports) == 1:
                names.extend(imports)
                joined.extend(spans[offset:offset + 8])
                continue
            name = f"FrozenBD02DegreeJoin{first}x{count}"
            fact = f"degreeJoin{first}x{count}"
            joins.append(f"theorem {fact} : Span degreePredicate {first} {count} := {root}")
            degree_module(folder, name, imports, joins)
            final.append(name)
            names.append(name)
            joined.append((first, count, fact))
        modules, spans = names, joined
    joins, (first, count, root) = join_degrees(spans)
    if (first, count) != (0, SIZE):
        raise ValueError("incomplete degree coverage")
    joins.extend([f"""theorem frozenDegrees (i : Nat) (hi : i < {SIZE}) :
    FrozenGraphCertificate.checkDegree rowAtRank degreeAtRank {SIZE} i = true :=
  {root} i (Nat.zero_le i) hi""",
                  "#check frozenDegrees", "#print axioms frozenDegrees"])
    degree_module(folder, "FrozenBD02Graph", [FINAL, *modules], joins)
    return blocks, final + ["FrozenBD02Graph"]


def manifest(folder, stage, names):
    (folder / f"graph-{stage}.txt").write_text("\n".join(names) + "\n", encoding="utf-8", newline="\n")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    folder = args.output.resolve()
    if folder == ROOT or ROOT in folder.parents:
        parser.error("use a generated-source directory outside the checkout")
    folder.mkdir(parents=True, exist_ok=True)
    masks, rows = graph_inputs(folder)
    common(folder, masks, OUTPUTS, ["FrozenBD02Inputs", "FrozenBD02GraphInputs"])
    blocks = [block(folder, masks, OUTPUTS, i, 6) for i in range(0, SIZE, 64)]
    modules, spans = zip(*blocks)
    aggregate(folder, modules, list(spans), OUTPUTS)
    degree_blocks, degree_final = degrees(folder, rows)
    manifest(folder, "inputs", ["FrozenBD02GraphInputs", COMMON, "FrozenBD02DegreePredicate"])
    manifest(folder, "blocks", [*modules, *degree_blocks])
    manifest(folder, "final", [FINAL, *degree_final])
    print(f"incidence_blocks={len(blocks)} degree_blocks={len(degree_blocks)} "
          f"checked_ordered_pairs={SIZE ** 2}")


if __name__ == "__main__":
    main()
