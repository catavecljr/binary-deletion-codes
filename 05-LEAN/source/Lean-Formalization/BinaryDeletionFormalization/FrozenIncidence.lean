module

public import BinaryDeletionFormalization.FrozenGraphCertificate
public import BinaryDeletionFormalization.PackedBallTable
public import BinaryDeletionFormalization.CliqueSplit

@[expose] public section

namespace BinaryDeletion.FrozenIncidence

open CliqueSearch FrozenGraphCertificate

/-- The column fragment covering a power-of-two block of consecutive ranks. -/
def columnBlock (column first depth : Nat) : Nat :=
  (column >>> first) &&& below (2 ^ depth)

/-- One integer comparison authenticates all incidence bits for this output
and rank block. At the final partial block, use only actual in-range ranks. -/
theorem column_block_sound {depth column output first k : Nat}
    (block : PackedBallTable depth)
    (checked : columnBlock column first depth = block.owners output) (hk : k < 2 ^ depth) :
    Has column (first + k) ↔ Has (block.get k) output := by
  have shifted : Has (column >>> first) k ↔ Has column (first + k) := by
    simp [Has, Nat.testBit_shiftRight, Nat.add_comm]
  calc
    Has column (first + k) ↔ Has (column >>> first) k := shifted.symm
    _ ↔ Has (columnBlock column first depth) k :=
      ⟨fun h => has_cap.mpr ⟨h, (has_below _ _).mpr hk⟩, fun h => (has_cap.mp h).1⟩
    _ ↔ Has (block.get k) output := by rw [checked, PackedBallTable.has_owners]; simp [hk]

/-- OR of the incidence columns indexed by the outputs of one vertex. -/
def gather (value : Nat → Nat) : List Nat → Nat
  | [] => 0
  | o :: os => value o ||| gather value os

private theorem has_gather (value : Nat → Nat) (outputs : List Nat) (j : Nat) :
    Has (gather value outputs) j ↔ ∃ o ∈ outputs, Has (value o) j := by
  induction outputs with
  | nil => simp [gather, Has]
  | cons o os ih =>
    rw [gather, has_cup, ih]
    constructor
    · rintro (hit | ⟨x, hx, hit⟩)
      · exact ⟨o, by simp, hit⟩
      · exact ⟨x, by simp [hx], hit⟩
    · rintro ⟨x, hx, hit⟩
      rcases List.mem_cons.mp hx with eq | rest
      · exact Or.inl (eq ▸ hit)
      · exact Or.inr ⟨x, rest, hit⟩

private theorem no_common_bit (a b : Nat) :
    a &&& b = 0 ↔ ¬ ∃ o, Has a o ∧ Has b o := by
  constructor
  · rintro hz ⟨o, ha, hb⟩
    have h := has_cap.mpr ⟨ha, hb⟩
    simpa [hz, Has] using h
  · intro hn
    by_contra he
    have h := has_cap.mp (has_log2 he)
    exact hn ⟨_, h⟩

def fromColumns (owner : Nat → Nat) (n i : Nat) (outputs : List Nat) : Nat :=
  diff (diff (below n) (single i)) (gather owner outputs)

/-- Check both the entire row and that the supplied output list represents
the input mask exactly, including any bits outside the intended range. -/
def checkRow (mask order owner row : Nat → Nat) (n i : Nat) (outputs : List Nat) : Bool :=
  (gather single outputs == mask (order i)) && (fromColumns owner n i outputs == row i)

theorem row_sound {mask order owner row : Nat → Nat} {n i j : Nat} {outputs : List Nat}
    (accepted : checkRow mask order owner row n i outputs = true)
    (incidence : ∀ o ∈ outputs, Has (owner o) j ↔ Has (mask (order j)) o) (hj : j < n) :
    (row i).testBit j = edge mask order i j := by
  obtain ⟨masks, rows⟩ := Bool.and_eq_true_iff.mp accepted
  have hm : gather single outputs = mask (order i) := beq_iff_eq.mp masks
  have hr : fromColumns owner n i outputs = row i := beq_iff_eq.mp rows
  have inMask (o : Nat) : Has (mask (order i)) o ↔ o ∈ outputs := by
    rw [← hm, has_gather]
    constructor
    · rintro ⟨x, hx, hit⟩
      exact (has_single.mp hit).symm ▸ hx
    · intro hin
      exact ⟨o, hin, has_single.mpr rfl⟩
  have overlap : Has (gather owner outputs) j ↔
      ∃ o, Has (mask (order i)) o ∧ Has (mask (order j)) o := by
    rw [has_gather]
    constructor
    · rintro ⟨o, ho, h⟩
      exact ⟨o, (inMask o).mpr ho, (incidence o ho).mp h⟩
    · rintro ⟨o, h, h'⟩
      have ho := (inMask o).mp h
      exact ⟨o, ho, (incidence o ho).mpr h'⟩
  apply Bool.eq_iff_iff.mpr
  change Has (row i) j ↔ edge mask order i j = true
  rw [← hr, fromColumns, has_diff, has_diff, has_below, has_single, overlap]
  rw [edge, Bool.and_eq_true_iff, bne_iff_ne, beq_iff_eq, no_common_bit]
  constructor
  · rintro ⟨⟨_, different⟩, disjoint⟩
    exact ⟨Ne.symm different, disjoint⟩
  · rintro ⟨different, disjoint⟩
    exact ⟨⟨hj, Ne.symm different⟩, disjoint⟩

end BinaryDeletion.FrozenIncidence
