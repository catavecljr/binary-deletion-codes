module

public import BinaryDeletionFormalization.BitMasks

@[expose] public section

namespace BinaryDeletion

open CliqueSearch

/-- A small-depth table indexed by consecutive vertex numbers. -/
inductive PackedBallTable : Nat → Type where
  | leaf (ball : Nat) : PackedBallTable 0
  | branch {depth : Nat} (lower upper : PackedBallTable depth) : PackedBallTable (depth + 1)

namespace PackedBallTable

def get {depth : Nat} (data : PackedBallTable depth) (i : Nat) : Nat :=
  match data with
  | .leaf ball => ball
  | @branch d low high =>
      if i < 2 ^ d then low.get i else high.get (i - 2 ^ d)

/-- Gather all vertices carrying `output`, one subtree at a time. -/
def owners {depth : Nat} (data : PackedBallTable depth) (output : Nat) : Nat :=
  match data with
  | .leaf ball => if ball.testBit output then 1 else 0
  | @branch d low high => low.owners output ||| (high.owners output <<< 2 ^ d)

theorem has_owners {depth : Nat} (data : PackedBallTable depth) (output i : Nat) :
    Has (data.owners output) i ↔ i < 2 ^ depth ∧ Has (data.get i) output := by
  induction data generalizing i with
  | leaf ball =>
    change Has (if ball.testBit output then 1 else 0) i ↔ i < 1 ∧ Has ball output
    by_cases hb : Has ball output
    · simp [hb, Has, Nat.testBit_one_eq_true_iff_self_eq_zero, Nat.lt_one_iff]
    · simp [Has, Bool.eq_false_iff.mpr hb]
  | @branch d l r hl hr =>
    let size := 2 ^ d
    have hs : 2 ^ (d + 1) = size + size := by simp [size, Nat.pow_succ, Nat.mul_two]
    rw [hs]
    change Has (l.owners output ||| (r.owners output <<< size)) i ↔
      i < size + size ∧ Has (if i < size then l.get i else r.get (i - size)) output
    rw [has_cup, hl]
    by_cases h : i < size
    · have hshift : ¬Has (r.owners output <<< size) i := by
        simp [Has, Nat.testBit_shiftLeft, h]
      have hsum : i < size + size := by omega
      have hd : i < 2 ^ d := h
      simp [h, hd, hshift, hsum]
    · have hge : size ≤ i := Nat.le_of_not_gt h
      have hshift : Has (r.owners output <<< size) i ↔ Has (r.owners output) (i - size) := by
        simp [Has, Nat.testBit_shiftLeft, hge]
      have hd : ¬i < 2 ^ d := h
      have hsub : i - size < 2 ^ d ↔ i < size + size := by
        change i - size < size ↔ i < size + size
        omega
      rw [hshift, hr, hsub]
      simp [h, hd]

end PackedBallTable
end BinaryDeletion
