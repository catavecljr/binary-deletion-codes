module

public import BinaryDeletionFormalization.CliqueSplit

@[expose] public section

namespace BinaryDeletion.Transpose64

open CliqueSearch

/-- Pack rows of 64 bits with the first row in the least significant bits. -/
def packRows (f : Nat → Nat) : Nat → Nat
  | 0 => 0
  | r + 1 => packRows f r ||| ((f r &&& below 64) <<< (64 * r))

theorem has_packRows (f : Nat → Nat) (rows i : Nat) :
    Has (packRows f rows) i ↔ i / 64 < rows ∧ Has (f (i / 64)) (i % 64) := by
  induction rows with
  | zero => simp [packRows, Has]
  | succ rows ih =>
    rw [packRows, has_cup, ih]
    have hbit : Has ((f rows &&& below 64) <<< (64 * rows)) i ↔
        i / 64 = rows ∧ Has (f rows) (i % 64) := by
      simp only [Has, Nat.testBit_shiftLeft, Nat.testBit_and, Bool.and_eq_true, decide_eq_true_eq]
      constructor
      · intro ⟨hl, hf, hb⟩
        have hh := (has_below 64 (i - 64 * rows)).mp hb
        have he : i / 64 = rows := by omega
        have hr : i - 64 * rows = i % 64 := by omega
        exact ⟨he, hr ▸ hf⟩
      · intro ⟨he, hf⟩
        have hl : 64 * rows ≤ i := by omega
        have hr : i - 64 * rows = i % 64 := by omega
        exact ⟨hl, hr.symm ▸ hf, (has_below 64 _).mpr (by omega)⟩
    rw [hbit]
    by_cases he : i / 64 = rows
    · simp [he]
    · have hlt : (i / 64 < rows + 1) ↔ i / 64 < rows := by omega
      simp [he, hlt]

theorem has_cell (f : Nat → Nat) (rows r c : Nat) (hr : r < rows) (hc : c < 64) :
    Has (packRows f rows) (64 * r + c) ↔ Has (f r) c := by
  have hdiv : (64 * r + c) / 64 = r := by omega
  have hmod : (64 * r + c) % 64 = c := by omega
  simp [has_packRows, hdiv, hmod, hr]

/-- A permutation step moves a bit up, down, or leaves it in place. -/
structure Plane where
  keep : Nat
  left : Nat
  right : Nat
  width : Nat

def leftAt (p : Plane) (i : Nat) : Bool := decide (p.width ≤ i) && p.left.testBit (i - p.width)

def oneStage (p : Plane) (x : Nat) : Nat :=
  (x &&& p.keep) ||| (((x &&& p.left) <<< p.width) ||| ((x &&& p.right) >>> p.width))

def sourceAt (p : Plane) (i : Nat) : Nat :=
  if p.keep.testBit i then i else if leftAt p i then i - p.width else p.width + i

def validAt (p : Plane) (i : Nat) : Bool :=
  let k := p.keep.testBit i
  let l := leftAt p i
  let r := p.right.testBit (p.width + i)
  ((k && !l && !r) || (!k && l && !r) || (!k && !l && r)) && decide (sourceAt p i < 4096)

theorem oneStage_bit (p : Plane) (i x : Nat) (h : validAt p i = true) :
    (oneStage p x).testBit i = x.testBit (sourceAt p i) := by
  have hspec : (oneStage p x).testBit i =
      ((x.testBit i && p.keep.testBit i) ||
        ((x.testBit (i - p.width) && leftAt p i) || (x.testBit (p.width + i) && p.right.testBit (p.width + i)))) := by
    simp only [oneStage, Nat.testBit_or, Nat.testBit_and, Nat.testBit_shiftLeft, Nat.testBit_shiftRight, leftAt, Nat.add_comm]
    ac_rfl
  rw [hspec]
  cases hk : p.keep.testBit i <;> cases hl : leftAt p i <;> cases hr : p.right.testBit (p.width + i) <;>
    simp [validAt, sourceAt, hk, hl, hr] at h ⊢

def shuffle : List Plane → Nat → Nat
  | [], x => x
  | p :: ps, x => oneStage p (shuffle ps x)

def traceIndex : List Plane → Nat → Nat
  | [], i => i
  | p :: ps, i => traceIndex ps (sourceAt p i)

theorem shuffle_bit (ps : List Plane) (hvalid : ∀ p ∈ ps, ∀ i < 4096, validAt p i = true)
    (x i : Nat) (hi : i < 4096) : (shuffle ps x).testBit i = x.testBit (traceIndex ps i) := by
  induction ps generalizing i with
  | nil => rfl
  | cons p ps ih =>
    have hp := hvalid p (by simp) i hi
    have hsrc : sourceAt p i < 4096 := of_decide_eq_true ((Bool.and_eq_true_iff.mp hp).2)
    rw [shuffle, oneStage_bit _ _ _ hp, traceIndex]
    exact ih (fun q hq => hvalid q (List.mem_cons_of_mem p hq)) _ hsrc

theorem transpose_cell (ps : List Plane) (hvalid : ∀ p ∈ ps, ∀ i < 4096, validAt p i = true)
    (hperm : ∀ i < 4096, traceIndex ps i = 64 * (i % 64) + (i / 64))
    (x row col : Nat) (hr : row < 64) (hc : col < 64) :
    Has (shuffle ps x) (64 * col + row) ↔ Has x (64 * row + col) := by
  have hb : 64 * col + row < 4096 := by omega
  have hdiv : (64 * col + row) / 64 = col := by omega
  have hmod : (64 * col + row) % 64 = row := by omega
  simp only [Has, shuffle_bit ps hvalid x _ hb, hperm _ hb, hdiv, hmod]

end BinaryDeletion.Transpose64
