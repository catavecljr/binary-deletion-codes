import BinaryDeletionFormalization.FrozenBound
import BinaryDeletionFormalization.BD04Exact
import FrozenBD04Coverage
import FrozenDecodeBinding
import FrozenBD04FullGraph
import FrozenBD04Degrees
import FrozenNodeChunksBD04All

namespace BinaryDeletion.Frozen.BD04

/-- The intrinsic graph on the actual frozen records, in the permutation used by the byte tree. -/
private theorem graphAndBound :
    NoBallClique 14 5 5 ∧ ∀ i < 9438,
      degreeAtRank i = (List.range 9438).countP
        (FrozenGraphCertificate.edge ballAt rankToIndex i) ∧
      (i + 1 < 9438 → FrozenGraphCertificate.Earlier rankToIndex degreeAtRank i (i + 1)) := by
  refine bd04_of_graph_certificate (inverse := indexToRank) ?_ frozenRanks frozenDegrees
    frozenCells NodeChunks.consumes
  intro b hb
  exact (boundRows_index b).mp ((frozen_membership b).mpr hb)

/-- A single certificate on the bound binary inputs and the frozen search order. -/
theorem frozenFileCertificate :
    decodeBallRecords 64 ballBytes = some boundRows ∧
    StrictMono (fun i : Fin 9438 => ballAt i.val) ∧
    FrozenTree.replayIndexed rowAtRank 9438 5 treeBytes.data = some 48 ∧
    NoBallClique 14 5 5 :=
  ⟨decode_frozen_file, frozenIndexOrder, NodeChunks.consumes, graphAndBound.1⟩

theorem noBallCliqueFromFrozenBytes : NoBallClique 14 5 5 :=
  frozenFileCertificate.2.2.2

/-- The six-word construction attains the upper bound checked on the frozen bytes. -/
theorem maxCodeSizeFromFrozenBytes : maxCodeSize 14 5 = 6 := by
  apply maxCodeSize_eq_of_exact
  refine ⟨BinaryDeletion.BD04.lowerBound, ?_⟩
  intro C hC
  exact Nat.le_of_lt_succ (code_card_le_of_noBallClique hC noBallCliqueFromFrozenBytes)

#check frozenFileCertificate
#print axioms frozenFileCertificate
set_option pp.fullNames true in
#check noBallCliqueFromFrozenBytes
#print axioms noBallCliqueFromFrozenBytes
set_option pp.fullNames true in
#check maxCodeSizeFromFrozenBytes
#print axioms maxCodeSizeFromFrozenBytes

end BinaryDeletion.Frozen.BD04
