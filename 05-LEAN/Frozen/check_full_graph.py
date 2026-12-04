"""Generate and kernel-check every BD-04 adjacency row and rank inverse in bounded blocks.

Uses the previously exported FrozenBD04Inputs and FrozenBD04GraphInputs modules.
All literals from this generator are untrusted until their Lean obligations pass.
"""
import argparse
from concurrent.futures import ThreadPoolExecutor
import json
import os
from pathlib import Path
import shlex
import subprocess
import time

from bind_bd04 import ROOT, references
from generate_graph_certificate import accessor
from generate_incidence_sample import packed, rank_order, window_proofs

NS = "BinaryDeletion.Frozen.BD04"
COMMON = "FrozenBD04FullGraphInputs"
FINAL = "FrozenBD04FullGraph"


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
    name = f"FrozenBD04FullGraphBlock{first:05}"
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


def generate(folder, fixture):
    if fixture:
        # The last block has two padded rows and the rank permutation is nontrivial.
        raw = [1, 2, 3, 4, 5, 6]
        def graph(masks):
            return [sum(1 << j for j,b in enumerate(masks) if i != j and not a & b)
                    for i,a in enumerate(masks)]
        deg = [v.bit_count() for v in graph(raw)]
        order = sorted(range(len(raw)), key=lambda j: (-deg[j], j))
        masks = [raw[j] for j in order]
        inputs = "FrozenFullGraphFixture"
        defs = []
        for name, vals in [("ballAt", raw), ("rankToIndex", order),
                           ("indexToRank", [order.index(j) for j in range(len(raw))]),
                           ("degreeAtRank", [deg[j] for j in order]), ("rowAtRank", graph(masks))]:
            defs.extend(accessor(name, vals))
        emit(folder, inputs, ["BinaryDeletionFormalization.FrozenIncidence"], "\n".join(defs))
        imports, depth, nout = [inputs], 2, 3
    else:
        data = references()["balls_14_5.bin"]
        raw = [int.from_bytes(data[i:i+64], "little") for i in range(0, len(data), 64)]
        order = rank_order(folder / "FrozenBD04GraphInputs.lean")
        if len(raw) != len(order):
            raise ValueError("rank and input cardinalities differ")
        masks = [raw[i] for i in order]
        imports, depth, nout = ["FrozenBD04Inputs", "FrozenBD04GraphInputs"], 6, 512
    common(folder, masks, nout, imports)
    blocks = [block(folder, masks, nout, i, depth) for i in range(0, len(masks), 1 << depth)]
    modules, spans = zip(*blocks)
    aggregate(folder, modules, list(spans), nout)
    print(f"ranks={len(masks)} outputs={nout} blocks={len(blocks)} "
          f"ordered_pairs={len(masks)**2} last_block={spans[-1][1]}", flush=True)
    return list(modules)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder", type=Path)
    parser.add_argument("logs", type=Path)
    parser.add_argument("--fixture", action="store_true")
    parser.add_argument("--generate-only", action="store_true")
    args = parser.parse_args()
    folder = args.folder.resolve()
    logs = args.logs.resolve()
    for target in (folder, logs):
        if target == ROOT or ROOT in target.parents:
            parser.error("keep generated proof modules and logs outside the checkout")
        target.mkdir(parents=True, exist_ok=True)
    modules = generate(folder, args.fixture)
    if args.generate_only:
        return
    env = os.environ.copy()
    env["LEAN_PATH"] = os.pathsep.join([str(folder), env["LEAN_PATH"]])

    def compile_one(name):
        cmd = ["lean", "--threads=1", "-s", "131072", "-o", name+".olean", name+".lean"]
        start = time.monotonic()
        proc = subprocess.run(cmd, env=env, cwd=folder, capture_output=True)
        header = json.dumps({"module": name, "command": shlex.join(cmd), "exit": proc.returncode,
                             "elapsed_s": round(time.monotonic()-start, 3)})
        (logs / (name+".log")).write_bytes((header+"\n").encode() + proc.stdout + proc.stderr)
        print(header, flush=True)
        if proc.returncode:
            print((proc.stdout + proc.stderr).decode(errors="replace")[-3000:], flush=True)
        proc.check_returncode()
        return proc.stdout.decode()

    if args.fixture:
        compile_one("FrozenFullGraphFixture")
    compile_one(COMMON)
    with ThreadPoolExecutor(max_workers=2) as pool:
        for i in range(0, len(modules), 2):
            list(pool.map(compile_one, modules[i:i+2]))
    log = compile_one(FINAL)
    for name in ["frozenCells", "frozenRanks"]:
        prefix = f"'{NS}.{name}' depends on axioms: ["
        report = [line for line in log.splitlines() if line.startswith(prefix)]
        if len(report) != 1 or not report[0].endswith("]"):
            raise ValueError(f"missing axiom report for {name}")
        axioms = set(report[0][len(prefix):-1].split(", "))
        if axioms - {"propext", "Classical.choice", "Quot.sound"}:
            raise ValueError(f"unexpected axioms for {name}: {axioms}")
        print(report[0], flush=True)


if __name__ == "__main__":
    main()
