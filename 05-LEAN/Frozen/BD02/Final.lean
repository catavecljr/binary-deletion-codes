import BinaryDeletionFormalization.FrozenCliqueBound
import BinaryDeletionFormalization.Constructions
import BinaryDeletionFormalization.Maximum
import FrozenBD02Decode
import FrozenBD02Graph
import FrozenNodeChunksBD02All

namespace BinaryDeletion.Frozen.BD02

private theorem graphAndBound :
    NoBallClique 12 4 5 ∧ ∀ i < 2508,
      degreeAtRank i = (List.range 2508).countP
        (FrozenGraphCertificate.edge ballAt rankToIndex i) ∧
      (i + 1 < 2508 → FrozenGraphCertificate.Earlier rankToIndex degreeAtRank i (i + 1)) := by
  apply bound_of_frozen_graph_certificate (n := 12) (t := 4) (inverse := indexToRank)
    (by decide +kernel) (by decide +kernel) _ frozenRanks frozenDegrees frozenCells NodeChunks.consumes
  intro b hb
  exact (boundRows_index b).mp ((frozen_membership b).mpr hb)

theorem frozenFileCertificate :
    decodeBallRecords 32 ballBytes = some boundRows ∧
    StrictMono (fun i : Fin 2508 => ballAt i.val) ∧
    FrozenTree.replayIndexed rowAtRank 2508 5 treeBytes.data = some 75 ∧
    NoBallClique 12 4 5 :=
  ⟨decode_frozen_file, frozenIndexOrder, NodeChunks.consumes, graphAndBound.1⟩

theorem noBallCliqueFromFrozenBytes : NoBallClique 12 4 5 :=
  frozenFileCertificate.2.2.2

-- Check the six-word construction alongside the new upper bound.
set_option maxHeartbeats 0 in
set_option maxRecDepth 24000 in
theorem maxCodeSizeFromFrozenBytes : maxCodeSize 12 4 = 6 := by
  apply maxCodeSize_eq_of_exact
  constructor
  · have h : IsDeletionCodeList 12 4 code12_4Words := by
      change code12_4Words.Pairwise (fun u v => Disjoint (deletionBall 12 4 u) (deletionBall 12 4 v))
      decide +kernel
    have hn : code12_4Words.Nodup := by decide +kernel
    refine ⟨code12_4, isDeletionCode_of_listPairwise h, ?_⟩
    change code12_4Words.toFinset.card = 6
    rw [List.toFinset_card_of_nodup hn]
    decide +kernel
  · intro C hC
    exact Nat.le_of_lt_succ (code_card_le_of_noBallClique hC noBallCliqueFromFrozenBytes)

#check frozenFileCertificate
#print axioms frozenFileCertificate
set_option pp.fullNames true in
#check noBallCliqueFromFrozenBytes
#print axioms noBallCliqueFromFrozenBytes
set_option pp.fullNames true in
#check maxCodeSizeFromFrozenBytes
#print axioms maxCodeSizeFromFrozenBytes

end BinaryDeletion.Frozen.BD02
