module

public import BinaryDeletionFormalization.Constructions
public import BinaryDeletionFormalization.Maximum
public import BinaryDeletionFormalization.BD02Weights
import BinaryDeletionFormalization.BD02Checks.Check00000
import BinaryDeletionFormalization.BD02Checks.Check00256
import BinaryDeletionFormalization.BD02Checks.Check00512
import BinaryDeletionFormalization.BD02Checks.Check00768
import BinaryDeletionFormalization.BD02Checks.Check01024
import BinaryDeletionFormalization.BD02Checks.Check01280
import BinaryDeletionFormalization.BD02Checks.Check01536
import BinaryDeletionFormalization.BD02Checks.Check01792
import BinaryDeletionFormalization.BD02Checks.Check02048
import BinaryDeletionFormalization.BD02Checks.Check02304
import BinaryDeletionFormalization.BD02Checks.Check02560
import BinaryDeletionFormalization.BD02Checks.Check02816
import BinaryDeletionFormalization.BD02Checks.Check03072
import BinaryDeletionFormalization.BD02Checks.Check03328
import BinaryDeletionFormalization.BD02Checks.Check03584
import BinaryDeletionFormalization.BD02Checks.Check03840

public section
namespace BinaryDeletion.BD02

set_option maxRecDepth 24000
set_option maxHeartbeats 0

private theorem allWords : BD01.scan qualifies 4096 0 = true :=
  (@BD01.combine qualifies 2048 2048 0 (@BD01.combine qualifies 1024 1024 0 (@BD01.combine qualifies 512 512 0 (@BD01.combine qualifies 256 256 0 check00000 check00256) (@BD01.combine qualifies 256 256 512 check00512 check00768)) (@BD01.combine qualifies 512 512 1024 (@BD01.combine qualifies 256 256 1024 check01024 check01280) (@BD01.combine qualifies 256 256 1536 check01536 check01792))) (@BD01.combine qualifies 1024 1024 2048 (@BD01.combine qualifies 512 512 2048 (@BD01.combine qualifies 256 256 2048 check02048 check02304) (@BD01.combine qualifies 256 256 2560 check02560 check02816)) (@BD01.combine qualifies 512 512 3072 (@BD01.combine qualifies 256 256 3072 check03072 check03328) (@BD01.combine qualifies 256 256 3584 check03584 check03840))))

theorem noClique : NoBallClique 12 4 5 := by
  apply OutputCover.noBallClique palette (unit := unit)
    (by decide +kernel) (by decide +kernel) ?_ weights_bound
  intro w hw
  exact BD01.scan_at allWords (Nat.zero_le w) (by simpa using hw)

theorem lowerBound : ∃ C : Finset (Word 12), IsDeletionCode 12 4 C ∧ C.card = 6 := by
  have h : IsDeletionCodeList 12 4 code12_4Words := by
    change code12_4Words.Pairwise (fun u v => Disjoint (deletionBall 12 4 u) (deletionBall 12 4 v))
    decide +kernel
  have hn : code12_4Words.Nodup := by decide +kernel
  refine ⟨code12_4, isDeletionCode_of_listPairwise h, ?_⟩
  change code12_4Words.toFinset.card = 6
  rw [List.toFinset_card_of_nodup hn]
  decide +kernel

theorem exactOptimum : IsExactOptimum 12 4 6 := by
  refine ⟨lowerBound, ?_⟩
  intro C hC
  exact Nat.le_of_lt_succ (code_card_le_of_noBallClique hC noClique)

theorem maxCodeSize_12_4 : maxCodeSize 12 4 = 6 := maxCodeSize_eq_of_exact exactOptimum

end BinaryDeletion.BD02
