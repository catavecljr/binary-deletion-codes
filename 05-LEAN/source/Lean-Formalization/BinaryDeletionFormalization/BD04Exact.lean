module

public import BinaryDeletionFormalization.Constructions
public import BinaryDeletionFormalization.Maximum
public import BinaryDeletionFormalization.WitnessMasks
public import BinaryDeletionFormalization.BD04Weights
import BinaryDeletionFormalization.BD04Checks.Check00000
import BinaryDeletionFormalization.BD04Checks.Check00256
import BinaryDeletionFormalization.BD04Checks.Check00512
import BinaryDeletionFormalization.BD04Checks.Check00768
import BinaryDeletionFormalization.BD04Checks.Check01024
import BinaryDeletionFormalization.BD04Checks.Check01280
import BinaryDeletionFormalization.BD04Checks.Check01536
import BinaryDeletionFormalization.BD04Checks.Check01792
import BinaryDeletionFormalization.BD04Checks.Check02048
import BinaryDeletionFormalization.BD04Checks.Check02304
import BinaryDeletionFormalization.BD04Checks.Check02560
import BinaryDeletionFormalization.BD04Checks.Check02816
import BinaryDeletionFormalization.BD04Checks.Check03072
import BinaryDeletionFormalization.BD04Checks.Check03328
import BinaryDeletionFormalization.BD04Checks.Check03584
import BinaryDeletionFormalization.BD04Checks.Check03840
import BinaryDeletionFormalization.BD04Checks.Check04096
import BinaryDeletionFormalization.BD04Checks.Check04352
import BinaryDeletionFormalization.BD04Checks.Check04608
import BinaryDeletionFormalization.BD04Checks.Check04864
import BinaryDeletionFormalization.BD04Checks.Check05120
import BinaryDeletionFormalization.BD04Checks.Check05376
import BinaryDeletionFormalization.BD04Checks.Check05632
import BinaryDeletionFormalization.BD04Checks.Check05888
import BinaryDeletionFormalization.BD04Checks.Check06144
import BinaryDeletionFormalization.BD04Checks.Check06400
import BinaryDeletionFormalization.BD04Checks.Check06656
import BinaryDeletionFormalization.BD04Checks.Check06912
import BinaryDeletionFormalization.BD04Checks.Check07168
import BinaryDeletionFormalization.BD04Checks.Check07424
import BinaryDeletionFormalization.BD04Checks.Check07680
import BinaryDeletionFormalization.BD04Checks.Check07936
import BinaryDeletionFormalization.BD04Checks.Check08192
import BinaryDeletionFormalization.BD04Checks.Check08448
import BinaryDeletionFormalization.BD04Checks.Check08704
import BinaryDeletionFormalization.BD04Checks.Check08960
import BinaryDeletionFormalization.BD04Checks.Check09216
import BinaryDeletionFormalization.BD04Checks.Check09472
import BinaryDeletionFormalization.BD04Checks.Check09728
import BinaryDeletionFormalization.BD04Checks.Check09984
import BinaryDeletionFormalization.BD04Checks.Check10240
import BinaryDeletionFormalization.BD04Checks.Check10496
import BinaryDeletionFormalization.BD04Checks.Check10752
import BinaryDeletionFormalization.BD04Checks.Check11008
import BinaryDeletionFormalization.BD04Checks.Check11264
import BinaryDeletionFormalization.BD04Checks.Check11520
import BinaryDeletionFormalization.BD04Checks.Check11776
import BinaryDeletionFormalization.BD04Checks.Check12032
import BinaryDeletionFormalization.BD04Checks.Check12288
import BinaryDeletionFormalization.BD04Checks.Check12544
import BinaryDeletionFormalization.BD04Checks.Check12800
import BinaryDeletionFormalization.BD04Checks.Check13056
import BinaryDeletionFormalization.BD04Checks.Check13312
import BinaryDeletionFormalization.BD04Checks.Check13568
import BinaryDeletionFormalization.BD04Checks.Check13824
import BinaryDeletionFormalization.BD04Checks.Check14080
import BinaryDeletionFormalization.BD04Checks.Check14336
import BinaryDeletionFormalization.BD04Checks.Check14592
import BinaryDeletionFormalization.BD04Checks.Check14848
import BinaryDeletionFormalization.BD04Checks.Check15104
import BinaryDeletionFormalization.BD04Checks.Check15360
import BinaryDeletionFormalization.BD04Checks.Check15616
import BinaryDeletionFormalization.BD04Checks.Check15872
import BinaryDeletionFormalization.BD04Checks.Check16128

public section
namespace BinaryDeletion.BD04

set_option maxRecDepth 24000
set_option maxHeartbeats 0

private theorem allWords : BD01.scan qualifies 16384 0 = true :=
  (@BD01.combine qualifies 8192 8192 0 (@BD01.combine qualifies 4096 4096 0 (@BD01.combine qualifies 2048 2048 0 (@BD01.combine qualifies 1024 1024 0 (@BD01.combine qualifies 512 512 0 (@BD01.combine qualifies 256 256 0 check00000 check00256) (@BD01.combine qualifies 256 256 512 check00512 check00768)) (@BD01.combine qualifies 512 512 1024 (@BD01.combine qualifies 256 256 1024 check01024 check01280) (@BD01.combine qualifies 256 256 1536 check01536 check01792))) (@BD01.combine qualifies 1024 1024 2048 (@BD01.combine qualifies 512 512 2048 (@BD01.combine qualifies 256 256 2048 check02048 check02304) (@BD01.combine qualifies 256 256 2560 check02560 check02816)) (@BD01.combine qualifies 512 512 3072 (@BD01.combine qualifies 256 256 3072 check03072 check03328) (@BD01.combine qualifies 256 256 3584 check03584 check03840)))) (@BD01.combine qualifies 2048 2048 4096 (@BD01.combine qualifies 1024 1024 4096 (@BD01.combine qualifies 512 512 4096 (@BD01.combine qualifies 256 256 4096 check04096 check04352) (@BD01.combine qualifies 256 256 4608 check04608 check04864)) (@BD01.combine qualifies 512 512 5120 (@BD01.combine qualifies 256 256 5120 check05120 check05376) (@BD01.combine qualifies 256 256 5632 check05632 check05888))) (@BD01.combine qualifies 1024 1024 6144 (@BD01.combine qualifies 512 512 6144 (@BD01.combine qualifies 256 256 6144 check06144 check06400) (@BD01.combine qualifies 256 256 6656 check06656 check06912)) (@BD01.combine qualifies 512 512 7168 (@BD01.combine qualifies 256 256 7168 check07168 check07424) (@BD01.combine qualifies 256 256 7680 check07680 check07936))))) (@BD01.combine qualifies 4096 4096 8192 (@BD01.combine qualifies 2048 2048 8192 (@BD01.combine qualifies 1024 1024 8192 (@BD01.combine qualifies 512 512 8192 (@BD01.combine qualifies 256 256 8192 check08192 check08448) (@BD01.combine qualifies 256 256 8704 check08704 check08960)) (@BD01.combine qualifies 512 512 9216 (@BD01.combine qualifies 256 256 9216 check09216 check09472) (@BD01.combine qualifies 256 256 9728 check09728 check09984))) (@BD01.combine qualifies 1024 1024 10240 (@BD01.combine qualifies 512 512 10240 (@BD01.combine qualifies 256 256 10240 check10240 check10496) (@BD01.combine qualifies 256 256 10752 check10752 check11008)) (@BD01.combine qualifies 512 512 11264 (@BD01.combine qualifies 256 256 11264 check11264 check11520) (@BD01.combine qualifies 256 256 11776 check11776 check12032)))) (@BD01.combine qualifies 2048 2048 12288 (@BD01.combine qualifies 1024 1024 12288 (@BD01.combine qualifies 512 512 12288 (@BD01.combine qualifies 256 256 12288 check12288 check12544) (@BD01.combine qualifies 256 256 12800 check12800 check13056)) (@BD01.combine qualifies 512 512 13312 (@BD01.combine qualifies 256 256 13312 check13312 check13568) (@BD01.combine qualifies 256 256 13824 check13824 check14080))) (@BD01.combine qualifies 1024 1024 14336 (@BD01.combine qualifies 512 512 14336 (@BD01.combine qualifies 256 256 14336 check14336 check14592) (@BD01.combine qualifies 256 256 14848 check14848 check15104)) (@BD01.combine qualifies 512 512 15360 (@BD01.combine qualifies 256 256 15360 check15360 check15616) (@BD01.combine qualifies 256 256 15872 check15872 check16128))))))

theorem noClique : NoBallClique 14 5 5 := by
  apply OutputCover.noBallClique palette (unit := unit)
    (by decide +kernel) (by decide +kernel) ?_ weights_bound
  intro w hw
  exact BD01.scan_at allWords (Nat.zero_le w) (by simpa using hw)

theorem lowerBound : ∃ C : Finset (Word 14), IsDeletionCode 14 5 C ∧ C.card = 6 := by
  have h : IsDeletionCodeList 14 5 code14_5Words := by
    have hs : code14_5Words.Pairwise (fun u v => fastWordMask 5 u &&& fastWordMask 5 v = 0) := by
      decide +kernel
    exact hs.imp (fun he => disjoint_of_fast_masks he)
  have hn : code14_5Words.Nodup := by decide +kernel
  refine ⟨code14_5, isDeletionCode_of_listPairwise h, ?_⟩
  change code14_5Words.toFinset.card = 6
  rw [List.toFinset_card_of_nodup hn]
  decide +kernel

theorem exactOptimum : IsExactOptimum 14 5 6 := by
  refine ⟨lowerBound, ?_⟩
  intro C hC
  exact Nat.le_of_lt_succ (code_card_le_of_noBallClique hC noClique)

theorem maxCodeSize_14_5 : maxCodeSize 14 5 = 6 := maxCodeSize_eq_of_exact exactOptimum

end BinaryDeletion.BD04
