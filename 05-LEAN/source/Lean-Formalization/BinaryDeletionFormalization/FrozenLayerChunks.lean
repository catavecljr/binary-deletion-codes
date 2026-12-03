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

/-- One mask is named once and restricted to the consecutive ranks of a proof.
Joining two slices then compares only their interval boundaries. -/
def vertexInterval (mask start count : Nat) : List Nat :=
  (List.range' start count).filter mask.testBit

theorem vertexInterval_add (mask start left right : Nat) :
    vertexInterval mask start (left + right) =
      vertexInterval mask start left ++ vertexInterval mask (start + left) right := by
  unfold vertexInterval
  rw [← List.range'_append_1, List.filter_append]

/-- Filtering an encoded pool by a graph-row mask intersects the two masks. -/
theorem vertexInterval_filter_mask (mask keep start count : Nat) :
    (vertexInterval mask start count).filter keep.testBit =
    vertexInterval (mask &&& keep) start count := by
  simp only [vertexInterval, List.filter_filter]
  apply List.filter_congr
  intro i _
  simp [Nat.testBit_and, Bool.and_comm]

/-- Clearing one present rank is exactly the removal used by the search. -/
theorem vertexInterval_erase (mask v start count : Nat) (hv : mask.testBit v = true) :
    (vertexInterval mask start count).filter (fun i => i != v) =
    vertexInterval (mask ^^^ (2 ^ v)) start count := by
  simp only [vertexInterval, List.filter_filter]
  apply List.filter_congr
  intro i _
  by_cases h : i = v
  · subst i
    simp [Nat.testBit_xor, hv]
  · simp [Nat.testBit_xor, h, Ne.symm h]

theorem Scan.joinIntervals {row : Nat → Nat} {a b c x y z s m n : Nat}
    (left : Scan row a b (vertexInterval x s m) (vertexInterval y s m) (vertexInterval z s m))
    (right : Scan row b c (vertexInterval x (s+m) n) (vertexInterval y (s+m) n)
      (vertexInterval z (s+m) n)) :
    Scan row a c (vertexInterval x s (m+n)) (vertexInterval y s (m+n))
      (vertexInterval z s (m+n)) := by
  simpa only [vertexInterval_add x s m n, vertexInterval_add y s m n,
    vertexInterval_add z s m n] using left.join right

theorem interval_join_eq {mask s m n : Nat} {xs ys : List Nat}
    (left : vertexInterval mask s m = xs)
    (right : vertexInterval mask (s+m) n = ys) :
    vertexInterval mask s (m+n) = xs ++ ys := by
  rw [vertexInterval_add, left, right]

theorem interval_ones {mask start count : Nat}
    (h : (mask >>> start) % 2^count = 2^count - 1) :
    vertexInterval mask start count = List.range' start count := by
  apply List.filter_eq_self.mpr
  intro v hv
  obtain ⟨i, hi, rfl⟩ := List.mem_range'.mp hv
  have hit := congrArg (fun x : Nat => x.testBit i) h
  simpa [hi] using hit

theorem interval_zeros {mask start count : Nat}
    (h : (mask >>> start) % 2^count = 0) :
    vertexInterval mask start count = [] := by
  apply List.filter_eq_nil_iff.mpr
  intro v hv
  obtain ⟨i, hi, rfl⟩ := List.mem_range'.mp hv
  have hit := congrArg (fun x : Nat => x.testBit i) h
  have bit : mask.testBit (start+i) = false := by simpa [hi] using hit
  simp [bit]

theorem interval_nonempty {mask width i : Nat} (hi : i < width)
    (hit : mask.testBit i = true) : vertexInterval mask 0 width ≠ [] := by
  have hm : i ∈ vertexInterval mask 0 width := List.mem_filter.mpr
    ⟨List.mem_range'.mpr ⟨i, hi, by simp⟩, hit⟩
  intro h
  rw [h] at hm
  cases hm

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
