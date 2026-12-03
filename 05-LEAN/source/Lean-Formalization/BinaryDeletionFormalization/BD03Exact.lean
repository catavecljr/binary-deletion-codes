module

public import BinaryDeletionFormalization.Constructions
public import BinaryDeletionFormalization.Maximum
public import BinaryDeletionFormalization.WitnessMasks
public import BinaryDeletionFormalization.BD03Validity
public import BinaryDeletionFormalization.BD03Search

public section
namespace BinaryDeletion.BD03

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

theorem noClique : NoBallClique 13 4 6 := by
  apply Residual.noBallClique modelValid (by decide +kernel) (by decide +kernel)
  intro C hC hp
  exact packingBound modelValid C hC hC hp

theorem lowerBound : ∃ C : Finset (Word 13), IsDeletionCode 13 4 C ∧ C.card = 7 := by
  have h : IsDeletionCodeList 13 4 code13_4Words := by
    have hs : code13_4Words.Pairwise (fun u v => fastWordMask 4 u &&& fastWordMask 4 v = 0) := by
      decide +kernel
    exact hs.imp (fun he => disjoint_of_fast_masks he)
  have hn : code13_4Words.Nodup := by decide +kernel
  refine ⟨code13_4, isDeletionCode_of_listPairwise h, ?_⟩
  change code13_4Words.toFinset.card = 7
  rw [List.toFinset_card_of_nodup hn]
  decide +kernel

theorem exactOptimum : IsExactOptimum 13 4 7 := by
  refine ⟨lowerBound, ?_⟩
  intro C hC
  exact Nat.le_of_lt_succ (code_card_le_of_noBallClique hC noClique)

theorem maxCodeSize_13_4 : maxCodeSize 13 4 = 7 := maxCodeSize_eq_of_exact exactOptimum

end BinaryDeletion.BD03
