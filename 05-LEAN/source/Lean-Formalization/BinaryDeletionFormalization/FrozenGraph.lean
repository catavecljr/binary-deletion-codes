module

public import BinaryDeletionFormalization.BitMasks
public import Mathlib.Data.List.Sort

@[expose] public section

namespace BinaryDeletion.FrozenGraph

open CliqueSearch

/-- Frozen adjacency is disjointness of two distinct deletion-ball masks. -/
def adjacent (a : Array Nat) (i j : Nat) : Bool :=
  i != j && ((a[i]! &&& a[j]!) == 0)

/-- Cache degrees before sorting. Ties use the original index in the sorted mask array. -/
def permutation (a : Array Nat) : List Nat :=
  let indices := List.range a.size
  let keyed := indices.map fun i => (i, indices.countP (adjacent a i))
  let ordered := keyed.insertionSort (fun x y =>
    x.2 > y.2 ∨ (x.2 = y.2 ∧ x.1 ≤ y.1))
  ordered.map Prod.fst

def orderedMasks (a : Array Nat) : Array Nat :=
  ((permutation a).map (fun i => a[i]!)).toArray

/-- Use the same graph predicate in the degree calculation and the ordered rows. -/
def rows (a : Array Nat) : Array Nat :=
  Array.ofFn fun i : Fin a.size => pack (adjacent a i.val) a.size

theorem has_row (a : Array Nat) (i : Fin a.size) (j : Nat) :
    Has ((rows a)[i.val]?.getD 0) j ↔ j < a.size ∧ adjacent a i.val j = true := by
  have hi := i.isLt
  simpa [rows, hi] using has_pack (adjacent a i.val) a.size j

theorem permutation_mem (a : Array Nat) (i : Nat) :
    i ∈ permutation a ↔ i < a.size := by
  simp [permutation, List.mem_insertionSort]

end BinaryDeletion.FrozenGraph
