"""Generate the six 64 by 64 bit-swap masks and their Lean index checks."""
from pathlib import Path
import sys


def masks(plane):
    axis = 1 << plane
    keep, left, right = 0, 0, 0
    for index in range(4096):
        row, column = divmod(index, 64)
        if bool(row & axis) == bool(column & axis):
            keep |= 1 << index
        elif row & axis:
            right |= 1 << index
        else:
            left |= 1 << index
    return keep, left, right, 63 * axis


def join_checks(proofs):
    if len(proofs) == 1:
        return proofs[0][2]
    mid = len(proofs) // 2
    left, right = proofs[:mid], proofs[mid:]
    start, split, end = left[0][0], right[0][0], right[-1][1]
    return (f"(@BD01.combine checkIndex {split-start} {end-split} {start} "
            f"{join_checks(left)} {join_checks(right)})")


planes = ",\n  ".join(f"⟨{hex(a)}, {hex(b)}, {hex(c)}, {d}⟩" for a, b, c, d in map(masks, range(6)))
checks = [(start, start + 64, f"index{start:04}") for start in range(0, 4096, 64)]
rows = "\n".join(f"private theorem {name} : BD01.scan checkIndex 64 {start} = true := by decide +kernel"
                 for start, _, name in checks)
source = f"""module

public import BinaryDeletionFormalization.TransposeKernel
public import BinaryDeletionFormalization.BD01Data

@[expose] public section
namespace BinaryDeletion.Transpose64

open CliqueSearch
set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 8192

def planes : List Plane := [
  {planes}]

def transpose (x : Nat) : Nat := shuffle planes x

private def checkIndex (i : Nat) : Bool :=
  planes.all (fun p => validAt p i) && (traceIndex planes i == 64 * (i % 64) + (i / 64))

{rows}

private theorem checked : BD01.scan checkIndex 4096 0 = true :=
  {join_checks(checks)}

private theorem indexOK (i : Nat) (hi : i < 4096) : checkIndex i = true :=
  BD01.scan_at checked (Nat.zero_le i) (by simpa using hi)

theorem transpose_bit (x row col : Nat) (hr : row < 64) (hc : col < 64) :
    Has (transpose x) (64 * col + row) ↔ Has x (64 * row + col) := by
  apply transpose_cell planes ?_ ?_ x row col hr hc
  · intro p hp i hi
    exact List.all_eq_true.mp ((Bool.and_eq_true_iff.mp (indexOK i hi)).1) p hp
  · intro i hi
    exact beq_iff_eq.mp ((Bool.and_eq_true_iff.mp (indexOK i hi)).2)

end BinaryDeletion.Transpose64
"""

Path(sys.argv[1]).write_text(source, encoding="utf-8", newline="\n")
