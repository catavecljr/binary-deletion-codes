module


public import BinaryDeletionFormalization.Reduction
public import Mathlib.Data.Finset.Powerset
public import Mathlib.Data.Finset.Lattice.Fold

@[expose] public section

namespace BinaryDeletion

/-- The maximum size of a length-n binary code correcting up to t deletions. -/
noncomputable def maxCodeSize (n t : Nat) : Nat := by
  classical
  exact ((Finset.univ : Finset (Word n)).powerset.filter
    (IsDeletionCodeAtMost n t)).sup Finset.card

/-- A matching construction and upper bound determine the actual maximum. -/
theorem maxCodeSize_eq_of_exact {n t m : Nat} (h : IsExactOptimum n t m) :
    maxCodeSize n t = m := by
  classical
  obtain ⟨⟨C, hC, hcard⟩, hUpper⟩ := h
  apply le_antisymm
  · unfold maxCodeSize
    apply Finset.sup_le
    intro D hD
    exact hUpper D (isDeletionCode_iff_atMost.mpr (Finset.mem_filter.mp hD).2)
  · rw [← hcard]
    unfold maxCodeSize
    apply Finset.le_sup
    exact Finset.mem_filter.mpr
      ⟨Finset.mem_powerset.mpr (Finset.subset_univ _), isDeletionCode_iff_atMost.mp hC⟩

end BinaryDeletion
