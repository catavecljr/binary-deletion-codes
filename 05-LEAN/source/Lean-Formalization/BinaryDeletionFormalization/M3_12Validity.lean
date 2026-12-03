module
public import BinaryDeletionFormalization.Constructions

public section

namespace BinaryDeletion

set_option maxRecDepth 100000
set_option maxHeartbeats 0

/-- The explicit verifier-order list contains no repeated codewords. -/
theorem code12_3_list_nodup : code12_3Words.Nodup := by
  decide

/-- Kernel-checked finite certificate: every pair of distinct listed
    codewords has disjoint exact-three-deletion balls. -/
theorem code12_3_list_valid : IsDeletionCodeList 12 3 code12_3Words := by
  change code12_3Words.Pairwise
    (fun u v => Disjoint (deletionBall 12 3 u) (deletionBall 12 3 v))
  decide

/-- The list certificate implies the original finite-set definition. -/
theorem code12_3_valid : IsDeletionCode 12 3 code12_3 := by
  exact isDeletionCode_of_listPairwise code12_3_list_valid

end BinaryDeletion
