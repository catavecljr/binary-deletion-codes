module

public import BinaryDeletionFormalization.Constructions
public import BinaryDeletionFormalization.Maximum
public import BinaryDeletionFormalization.WitnessMasks
public import BinaryDeletionFormalization.BD05Validity
public import BinaryDeletionFormalization.BD05Search

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

theorem noClique : NoBallClique 15 5 6 := by
  apply Residual.noBallClique modelValid (by decide +kernel) (by decide +kernel)
  intro C hC hp
  exact packingBound modelValid C hC hC hp

theorem lowerBound : ∃ C : Finset (Word 15), IsDeletionCode 15 5 C ∧ C.card = 7 := by
  have h : IsDeletionCodeList 15 5 code15_5Words := by
    have hs : code15_5Words.Pairwise (fun u v => fastWordMask 5 u &&& fastWordMask 5 v = 0) := by
      decide +kernel
    exact hs.imp (fun he => disjoint_of_fast_masks he)
  have hn : code15_5Words.Nodup := by decide +kernel
  refine ⟨code15_5, isDeletionCode_of_listPairwise h, ?_⟩
  change code15_5Words.toFinset.card = 7
  rw [List.toFinset_card_of_nodup hn]
  decide +kernel

theorem exactOptimum : IsExactOptimum 15 5 7 := by
  refine ⟨lowerBound, ?_⟩
  intro C hC
  exact Nat.le_of_lt_succ (code_card_le_of_noBallClique hC noClique)

theorem maxCodeSize_15_5 : maxCodeSize 15 5 = 7 := maxCodeSize_eq_of_exact exactOptimum

end BinaryDeletion.BD05
