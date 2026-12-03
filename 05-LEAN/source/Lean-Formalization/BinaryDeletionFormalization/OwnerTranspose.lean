module

public import BinaryDeletionFormalization.ResidualModel
public import BinaryDeletionFormalization.Transpose64Data

@[expose] public section

namespace BinaryDeletion.Residual

open CliqueSearch Transpose64

def ballBlock (m : Model) (row col : Nat) : Nat :=
  packRows (fun i => ball m (64 * row + i) >>> (64 * col)) 64

def ownerBlock (m : Model) (row col : Nat) : Nat :=
  packRows (fun j => m.owner (64 * col + j) >>> (64 * row)) 64

def blockOK (m : Model) (row col : Nat) : Bool :=
  transpose (ballBlock m row col) == ownerBlock m row col

theorem ownerOfBlocks {m : Model} {rows cols : Nat}
    (hr : 64 * rows = 2 ^ m.depth)
    (ht : ∀ o < 64 * cols, m.owner o < 2 ^ (2 ^ m.depth))
    (hcheck : ∀ r < rows, ∀ c < cols, blockOK m r c = true)
    (o : Nat) (ho : o < 64 * cols) : ownerOK m o = true := by
  apply beq_iff_eq.mpr
  apply Nat.eq_of_testBit_eq
  intro i
  have hbool : Has (m.owner o) i ↔ Has (m.balls.owners o) i := by
    rw [PackedBallTable.has_owners]
    by_cases hi : i < 2 ^ m.depth
    · rw [and_iff_right hi]
      let r := i / 64
      let c := o / 64
      let ir := i % 64
      let oc := o % 64
      have hir : ir < 64 := Nat.mod_lt i (by decide)
      have hoc : oc < 64 := Nat.mod_lt o (by decide)
      have hir' : 64 * r + ir = i := Nat.div_add_mod i 64
      have hoc' : 64 * c + oc = o := Nat.div_add_mod o 64
      have hr' : r < rows := by
        change i / 64 < rows
        omega
      have hc' : c < cols := by
        change o / 64 < cols
        omega
      have heq : transpose (ballBlock m r c) = ownerBlock m r c :=
        beq_iff_eq.mp (hcheck r hr' c hc')
      have hb := transpose_bit (ballBlock m r c) ir oc hir hoc
      rw [heq, ownerBlock, ballBlock, has_cell _ _ _ _ hoc hir, has_cell _ _ _ _ hir hoc] at hb
      simpa only [Has, Nat.testBit_shiftRight, hir', hoc', ball] using hb
    · have hn : (m.owner o).testBit i = false := by
        apply Nat.testBit_lt_two_pow
        exact (ht o ho).trans_le (Nat.pow_le_pow_right (by decide) (Nat.le_of_not_gt hi))
      simp [hi, Has, hn]
  cases hf : (m.owner o).testBit i <;> cases hg : (m.balls.owners o).testBit i <;>
    simp [Has, hf, hg] at hbool ⊢

end BinaryDeletion.Residual
