"""Generate one restricted owner-column and row proof from existing hosted inputs."""
import argparse
from pathlib import Path

from bind_bd04 import ROOT, references
from generate_graph_certificate import accessor

NS = "BinaryDeletion.Frozen.BD04.IncidenceSample"
MODULE = "FrozenIncidenceSample"


def rank_order(path):
    """Read the small rankToIndex literal prefix, never parse the large row constants."""
    order = []
    in_part = False
    with path.open(encoding="utf-8") as src:
        for line in src:
            line = line.strip()
            if line.startswith("private def rankToIndexParts "):
                break
            if line.startswith("private def rankToIndexPart"):
                in_part = True
            elif in_part:
                order.append(int(line.rstrip(",]"), 16))
                if line.endswith("]"):
                    in_part = False
    if sorted(order) != list(range(9438)):
        raise ValueError("expected a permutation of the 9,438 original mask indices")
    return order


def real_inputs(folder, rank):
    size = 9438
    if not 0 <= rank < size:
        raise ValueError("sample row outside graph")
    data = references()["balls_14_5.bin"]
    original = [int.from_bytes(data[i:i+64], "little") for i in range(0, len(data), 64)]
    order = rank_order(folder / "FrozenBD04GraphInputs.lean")
    width = (size+7)//8
    path = folder / "FrozenBD04OrderedRows.bin"
    if path.stat().st_size != size*width:
        raise ValueError("incorrect ranked adjacency row file size")
    with path.open("rb") as src:
        src.seek(width*rank)
        row = int.from_bytes(src.read(width), "little")
    return [original[i] for i in order], 512, row


def packed(numbers):
    if len(numbers) == 1:
        return f"(.leaf {hex(numbers[0])})"
    half = len(numbers)//2
    return f"(.branch {packed(numbers[:half])} {packed(numbers[half:])})"


def module(out, suffix, imports, body):
    path = out / f"{MODULE}{suffix}.lean"
    lines = [*(f"import {name}" for name in imports), "", f"namespace {NS}",
             "open BinaryDeletion.FrozenIncidence", "set_option maxRecDepth 80000",
             "set_option maxHeartbeats 0", "", *body, "", f"end {NS}", ""]
    path.write_text("\n".join(lines), encoding="utf-8", newline="\n")
    print(f"generated={path.name} bytes={path.stat().st_size}")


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


def emit(out, masks, noutputs, row, rank, first, depth, fixture):
    size, count = len(masks), 2**depth
    if not (0 <= first <= size-count):
        raise ValueError("sample block must contain complete in-range ranks")
    owners = [0]*noutputs
    for r, mask in enumerate(masks):
        while mask:
            bit = mask & -mask
            owners[bit.bit_length()-1] |= 1 << r
            mask ^= bit
    outputs = [o for o in range(noutputs) if masks[rank] & (1 << o)]
    conflicts = 1 << rank
    for o in outputs:
        conflicts |= owners[o]
    if ((1 << size)-1) & ~conflicts != row:
        raise ValueError("supplied row differs from the transposed mask union")

    imports = ["BinaryDeletionFormalization.FrozenIncidence"]
    body = []
    if fixture:
        body += list(accessor("ballAt", masks))
        body += ["def rankToIndex (i : Nat) := i"]
        # The sample reads only its designated row. Supply the complete four-row graph.
        fixture_rows = [sum(1 << j for j, b in enumerate(masks) if i != j and not (a & b))
                        for i, a in enumerate(masks)]
        body += list(accessor("rowAtRank", fixture_rows))
    else:
        imports += ["FrozenBD04Inputs", "FrozenBD04GraphInputs"]
    body += list(accessor("ownerAt", owners))
    body += [f"def sampleBlock : PackedBallTable {depth} := {packed(masks[first:first+count])}",
             f"def sampleOutputs : List Nat := {outputs}",
             f"def sampleRowBits : Nat := {hex(row)}",
             "def window (p : Nat → Bool) (base count : Nat) : Bool :=",
             "  (List.range count).all (fun d => p (base+d))",
             "theorem windowAt {p : Nat → Bool} {base count i : Nat} (ok : window p base count = true)",
             "    (lo : base ≤ i) (hi : i < base+count) : p i = true := by",
             "  change (List.range count).all (fun d => p (base+d)) = true at ok",
             "  have hit := List.all_eq_true.mp ok (i-base) (List.mem_range.mpr (by omega))",
             "  have off : base + (i-base) = i := by omega",
             "  simpa only [off] using hit"]
    module(out, "Inputs", imports, body)

    block = [f"def maskPass (j : Nat) := sampleBlock.get j == ballAt (rankToIndex ({first}+j))",
             f"def colPass (o : Nat) := columnBlock (ownerAt o) {first} {depth} == sampleBlock.owners o"]
    block += window_proofs("masks", "maskPass", count)
    block += window_proofs("cols", "colPass", noutputs)
    block += ["#print axioms masksAll", "#print axioms colsAll"]
    module(out, "Block", [MODULE+"Inputs"], block)

    row_checks = [f"theorem literal_agrees : sampleRowBits = rowAtRank {rank} := by decide +kernel",
                  f"theorem row_accepted : checkRow ballAt rankToIndex ownerAt rowAtRank {size} {rank} sampleOutputs = true := by decide +kernel",
                  f"theorem outputs_fit : sampleOutputs.all (fun o => decide (o < {noutputs})) = true := by decide +kernel",
                  "#print axioms row_accepted"]
    module(out, "Row", [MODULE+"Inputs"], row_checks)

    bridge = [f"theorem sampledEdges (j : Nat) (hj : j < {count}) :",
              f"    (rowAtRank {rank}).testBit ({first}+j) = FrozenGraphCertificate.edge ballAt rankToIndex {rank} ({first}+j) := by",
              "  refine BinaryDeletion.FrozenIncidence.row_sound row_accepted ?_ (by omega)",
              "  intro o ho",
              f"  have ho' : o < {noutputs} := of_decide_eq_true (List.all_eq_true.mp outputs_fit o ho)",
              f"  have hc : columnBlock (ownerAt o) {first} {depth} = sampleBlock.owners o := beq_iff_eq.mp (colsAll o ho')",
              f"  have hm : sampleBlock.get j = ballAt (rankToIndex ({first}+j)) := beq_iff_eq.mp (masksAll j hj)",
              "  rw [← hm]",
              "  exact column_block_sound sampleBlock hc hj",
              "#check sampledEdges", "#print axioms sampledEdges"]
    module(out, "", [MODULE+"Block", MODULE+"Row"], bridge)
    print(f"ranks=[{first},{first+count}) outputs={noutputs} probe_rank={rank} "
          f"set_outputs={len(outputs)} requested_logical_edges={count}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", type=Path, help="external directory with generated graph and ball modules")
    parser.add_argument("--first", type=int, default=0, help="first ranked vertex of a full 64-rank block")
    parser.add_argument("--row", type=int, default=0, help="rank of the full numeric row to check")
    parser.add_argument("--fixture", action="store_true", help="use the tiny four-mask test graph")
    args = parser.parse_args()
    folder = args.directory.resolve()
    if ROOT == folder or ROOT in folder.parents:
        parser.error("keep the generated modules outside the checkout")
    folder.mkdir(parents=True, exist_ok=True)
    if args.fixture:
        if args.first != 0 or args.row != 0:
            parser.error("the four-mask fixture uses --first 0 --row 0")
        emit(folder, [1, 6, 2, 5], 3, 6, 0, 0, 2, True)
    else:
        masks, noutputs, row = real_inputs(folder, args.row)
        emit(folder, masks, noutputs, row, args.row, args.first, 6, False)


if __name__ == "__main__":
    main()
