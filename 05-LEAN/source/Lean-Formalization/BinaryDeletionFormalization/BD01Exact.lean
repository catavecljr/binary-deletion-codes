
module

public import BinaryDeletionFormalization.Maximum
public import BinaryDeletionFormalization.M3_12
import BinaryDeletionFormalization.BD01ModelChecked
import BinaryDeletionFormalization.BD01SearchChecked

public section
namespace BinaryDeletion.BD01

/-- Matching lower and upper bounds for binary words of length 12 and three deletions. -/
theorem exactOptimum : IsExactOptimum 12 3 12 := by
  refine ⟨lower_12_3, ?_⟩
  intro C hC
  have hm := TableProofs.modelValid
  exact Nat.le_of_lt_succ
    (code_card_le_of_noBallClique hC (noBallClique_of_search hm (rootBound hm)))

/-- The maximum cardinality for correction of up to three deletions at length 12. -/
theorem maxCodeSize_12_3 : maxCodeSize 12 3 = 12 :=
  maxCodeSize_eq_of_exact exactOptimum

end BinaryDeletion.BD01
