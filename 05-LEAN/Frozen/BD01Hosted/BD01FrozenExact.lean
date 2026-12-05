import FrozenFastBound
import BD01ReplayPartitioned
import FrozenBD01Decode
import FrozenBD01FullGraph
import FrozenBD01Degrees
import BinaryDeletionFormalization.Constructions
import BinaryDeletionFormalization.Maximum
import BinaryDeletionFormalization.WitnessMasks

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.CliqueSearch

set_option maxRecDepth 80000
set_option maxHeartbeats 0

theorem frozenGraphAndBound :
    NoBallClique 12 3 11 ∧ ∀ i < 3498,
      degreeAtRank i = (List.range 3498).countP
        (FrozenGraphCertificate.edge ballAt rankToIndex i) ∧
      (i+1 < 3498 → FrozenGraphCertificate.Earlier rankToIndex degreeAtRank i (i+1)) := by
  refine FrozenFast.bound_of_frozen_graph_certificate (inverse := indexToRank)
    (by decide +kernel) (by decide +kernel) ?_ frozenRanks frozenDegrees frozenCells ?_
  · intro b h
    exact (boundRows_index b).mp ((frozen_membership b).mpr h)
  · intro C domain clique
    exact FrozenWide.replay_sound Raw.consumes C domain clique

theorem frozenFileCertificate :
    decodeBallRecords 64 ballBytes = some boundRows ∧
      StrictMono (fun i : Fin 3498 => ballAt i) ∧
      FrozenWide.replayFile rowAtRank 15 3498 treeBytes.data 11 = some 1990243 ∧
      NoBallClique 12 3 11 :=
  ⟨decode_frozen_file, frozenIndexOrder, Raw.consumes, frozenGraphAndBound.1⟩

theorem noBallCliqueFromFrozenBytes : NoBallClique 12 3 11 :=
  frozenFileCertificate.2.2.2

theorem maxCodeSizeFromFrozenBytes : maxCodeSize 12 3 = 12 := by
  apply maxCodeSize_eq_of_exact
  constructor
  · have hs : code12_3Words.Pairwise (fun u v => fastWordMask 3 u &&& fastWordMask 3 v = 0) := by
      decide +kernel
    have h : IsDeletionCodeList 12 3 code12_3Words := hs.imp (fun he => disjoint_of_fast_masks he)
    have hn : code12_3Words.Nodup := by decide +kernel
    refine ⟨code12_3, isDeletionCode_of_listPairwise h, ?_⟩
    change code12_3Words.toFinset.card = 12
    rw [List.toFinset_card_of_nodup hn]
    decide +kernel
  · intro C hC
    exact Nat.le_of_lt_succ (code_card_le_of_noBallClique hC noBallCliqueFromFrozenBytes)

#check frozenFileCertificate
#print axioms frozenFileCertificate
#check noBallCliqueFromFrozenBytes
#print axioms noBallCliqueFromFrozenBytes
#check maxCodeSizeFromFrozenBytes
#print axioms maxCodeSizeFromFrozenBytes

end BinaryDeletion.Frozen.BD01
