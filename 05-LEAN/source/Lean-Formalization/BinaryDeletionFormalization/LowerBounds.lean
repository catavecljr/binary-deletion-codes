import BinaryDeletionFormalization.Constructions

namespace BinaryDeletion

/-- Lower-bound witness: M_3(12) ≥ 12. -/
theorem code12_3_valid : IsDeletionCode 12 3 code12_3 := by
  decide

/-- Lower-bound witness: M_4(12) ≥ 6. -/
theorem code12_4_valid : IsDeletionCode 12 4 code12_4 := by
  decide

/-- Lower-bound witness: M_4(13) ≥ 7. -/
theorem code13_4_valid : IsDeletionCode 13 4 code13_4 := by
  decide

/-- Lower-bound witness: M_5(14) ≥ 6. -/
theorem code14_5_valid : IsDeletionCode 14 5 code14_5 := by
  decide

/-- Lower-bound witness: M_5(15) ≥ 7. -/
theorem code15_5_valid : IsDeletionCode 15 5 code15_5 := by
  decide

theorem lower_12_3 : ∃ C : Finset (Word 12), IsDeletionCode 12 3 C ∧ C.card = 12 := by
  refine ⟨code12_3, code12_3_valid, ?_⟩
  decide

theorem lower_12_4 : ∃ C : Finset (Word 12), IsDeletionCode 12 4 C ∧ C.card = 6 := by
  refine ⟨code12_4, code12_4_valid, ?_⟩
  decide

theorem lower_13_4 : ∃ C : Finset (Word 13), IsDeletionCode 13 4 C ∧ C.card = 7 := by
  refine ⟨code13_4, code13_4_valid, ?_⟩
  decide

theorem lower_14_5 : ∃ C : Finset (Word 14), IsDeletionCode 14 5 C ∧ C.card = 6 := by
  refine ⟨code14_5, code14_5_valid, ?_⟩
  decide

theorem lower_15_5 : ∃ C : Finset (Word 15), IsDeletionCode 15 5 C ∧ C.card = 7 := by
  refine ⟨code15_5, code15_5_valid, ?_⟩
  decide

end BinaryDeletion
