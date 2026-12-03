module
public import BinaryDeletionFormalization.M3_12Validity

public section

namespace BinaryDeletion

/-- Certified lower bound M_3(12) ≥ 12, including the exact code size. -/
theorem lower_12_3 :
    ∃ C : Finset (Word 12), IsDeletionCode 12 3 C ∧ C.card = 12 := by
  refine ⟨code12_3, code12_3_valid, ?_⟩
  change code12_3Words.toFinset.card = 12
  rw [List.toFinset_card_of_nodup code12_3_list_nodup]
  decide

end BinaryDeletion
