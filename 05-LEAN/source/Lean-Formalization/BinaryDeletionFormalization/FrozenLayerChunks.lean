module

public import BinaryDeletionFormalization.FrozenNodeChunks

@[expose] public section

namespace BinaryDeletion.FrozenTree.Chunks

/-- Accumulated neighbours after one slice of the greedy colour scan. -/
def afterSlice (row : Nat → Nat) : Nat → List Nat → Nat
  | blocked, [] => blocked
  | blocked, v :: vs =>
      afterSlice row (if blocked.testBit v then blocked else blocked ||| row v) vs

theorem layer_append (row : Nat → Nat) (blocked : Nat) (xs ys : List Nat) :
    layer row blocked (xs ++ ys) =
      let left := layer row blocked xs
      let right := layer row (afterSlice row blocked xs) ys
      (left.1 ++ right.1, left.2 ++ right.2) := by
  induction xs generalizing blocked with
  | nil => simp [layer, afterSlice]
  | cons v vs ih =>
    by_cases h : blocked.testBit v = true <;> simp [layer, afterSlice, h, ih]

theorem joinSlices {row : Nat → Nat} {before after : Nat}
    {xs ys a b c d : List Nat} (left : layer row before xs = (a, b))
    (boundary : afterSlice row before xs = after) (right : layer row after ys = (c, d)) :
    layer row before (xs ++ ys) = (a ++ c, b ++ d) := by
  rw [layer_append, left, boundary, right]

/-- Both the partition and the outgoing blocked mask of a consecutive scan. -/
structure Scan (row : Nat → Nat) (before after : Nat) (xs keep defer : List Nat) : Prop where
  result : layer row before xs = (keep, defer)
  boundary : afterSlice row before xs = after

private theorem afterSlice_append (row : Nat → Nat) (before : Nat) (xs ys : List Nat) :
    afterSlice row before (xs ++ ys) = afterSlice row (afterSlice row before xs) ys := by
  induction xs generalizing before with
  | nil => rfl
  | cons v vs ih => simp only [List.cons_append, afterSlice, ih]

theorem Scan.join {row : Nat → Nat} {a b c : Nat}
    {xs ys keepL keepR deferL deferR : List Nat}
    (left : Scan row a b xs keepL deferL) (right : Scan row b c ys keepR deferR) :
    Scan row a c (xs ++ ys) (keepL ++ keepR) (deferL ++ deferR) :=
  ⟨joinSlices left.result left.boundary right.result, by
    rw [afterSlice_append, left.boundary, right.boundary]⟩

theorem prependLayer {row : Nat → Nat} {p a b : List Nat} {fuel : Nat}
    {cols : List (List Nat)} (ne : p ≠ []) (scan : layer row 0 p = (a, b))
    (tail : layers row fuel b = some cols) : layers row (fuel+1) p = some (a :: cols) := by
  cases p with
  | nil => exact False.elim (ne rfl)
  | cons v vs => simp [layers, scan, tail]

theorem prependCutoff {row : Nat → Nat} {p a b : List Nat} {k : Nat}
    (scan : layer row 0 p = (a, b)) (tail : cutoff row k b = true) :
    cutoff row (k+1) p = true := by
  simpa only [cutoff, scan] using tail

theorem cutoffEmpty (row : Nat → Nat) (k : Nat) : cutoff row k [] = true := by
  induction k with
  | zero => rfl
  | succ _ ih => simpa only [cutoff, layer] using ih

end BinaryDeletion.FrozenTree.Chunks
