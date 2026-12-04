import FrozenBD01FullGraphBlock00000
import FrozenBD01FullGraphBlock00064
import FrozenBD01FullGraphBlock00128
import FrozenBD01FullGraphBlock00192
import FrozenBD01FullGraphBlock00256
import FrozenBD01FullGraphBlock00320
import FrozenBD01FullGraphBlock00384
import FrozenBD01FullGraphBlock00448
import FrozenBD01FullGraphBlock00512
import FrozenBD01FullGraphBlock00576
import FrozenBD01FullGraphBlock00640
import FrozenBD01FullGraphBlock00704
import FrozenBD01FullGraphBlock00768
import FrozenBD01FullGraphBlock00832
import FrozenBD01FullGraphBlock00896
import FrozenBD01FullGraphBlock00960
import FrozenBD01FullGraphBlock01024
import FrozenBD01FullGraphBlock01088
import FrozenBD01FullGraphBlock01152
import FrozenBD01FullGraphBlock01216
import FrozenBD01FullGraphBlock01280
import FrozenBD01FullGraphBlock01344
import FrozenBD01FullGraphBlock01408
import FrozenBD01FullGraphBlock01472
import FrozenBD01FullGraphBlock01536
import FrozenBD01FullGraphBlock01600
import FrozenBD01FullGraphBlock01664
import FrozenBD01FullGraphBlock01728
import FrozenBD01FullGraphBlock01792
import FrozenBD01FullGraphBlock01856
import FrozenBD01FullGraphBlock01920
import FrozenBD01FullGraphBlock01984
import FrozenBD01FullGraphBlock02048
import FrozenBD01FullGraphBlock02112
import FrozenBD01FullGraphBlock02176
import FrozenBD01FullGraphBlock02240
import FrozenBD01FullGraphBlock02304
import FrozenBD01FullGraphBlock02368
import FrozenBD01FullGraphBlock02432
import FrozenBD01FullGraphBlock02496
import FrozenBD01FullGraphBlock02560
import FrozenBD01FullGraphBlock02624
import FrozenBD01FullGraphBlock02688
import FrozenBD01FullGraphBlock02752
import FrozenBD01FullGraphBlock02816
import FrozenBD01FullGraphBlock02880
import FrozenBD01FullGraphBlock02944
import FrozenBD01FullGraphBlock03008
import FrozenBD01FullGraphBlock03072
import FrozenBD01FullGraphBlock03136
import FrozenBD01FullGraphBlock03200
import FrozenBD01FullGraphBlock03264
import FrozenBD01FullGraphBlock03328
import FrozenBD01FullGraphBlock03392
import FrozenBD01FullGraphBlock03456

namespace BinaryDeletion.Frozen.BD01
open CliqueSearch FrozenGraphCertificate FrozenIncidence
set_option maxRecDepth 80000
set_option maxHeartbeats 0

private theorem span0_128 : FullGraph.Interval 0 128 :=
  FullGraph.join (a := 64) (b := 64) FullGraph.Block00000.verified FullGraph.Block00064.verified
private theorem span128_128 : FullGraph.Interval 128 128 :=
  FullGraph.join (a := 64) (b := 64) FullGraph.Block00128.verified FullGraph.Block00192.verified
private theorem span256_128 : FullGraph.Interval 256 128 :=
  FullGraph.join (a := 64) (b := 64) FullGraph.Block00256.verified FullGraph.Block00320.verified
private theorem span384_128 : FullGraph.Interval 384 128 :=
  FullGraph.join (a := 64) (b := 64) FullGraph.Block00384.verified FullGraph.Block00448.verified
private theorem span512_128 : FullGraph.Interval 512 128 :=
  FullGraph.join (a := 64) (b := 64) FullGraph.Block00512.verified FullGraph.Block00576.verified
private theorem span640_128 : FullGraph.Interval 640 128 :=
  FullGraph.join (a := 64) (b := 64) FullGraph.Block00640.verified FullGraph.Block00704.verified
private theorem span768_128 : FullGraph.Interval 768 128 :=
  FullGraph.join (a := 64) (b := 64) FullGraph.Block00768.verified FullGraph.Block00832.verified
private theorem span896_128 : FullGraph.Interval 896 128 :=
  FullGraph.join (a := 64) (b := 64) FullGraph.Block00896.verified FullGraph.Block00960.verified
private theorem span1024_128 : FullGraph.Interval 1024 128 :=
  FullGraph.join (a := 64) (b := 64) FullGraph.Block01024.verified FullGraph.Block01088.verified
private theorem span1152_128 : FullGraph.Interval 1152 128 :=
  FullGraph.join (a := 64) (b := 64) FullGraph.Block01152.verified FullGraph.Block01216.verified
private theorem span1280_128 : FullGraph.Interval 1280 128 :=
  FullGraph.join (a := 64) (b := 64) FullGraph.Block01280.verified FullGraph.Block01344.verified
private theorem span1408_128 : FullGraph.Interval 1408 128 :=
  FullGraph.join (a := 64) (b := 64) FullGraph.Block01408.verified FullGraph.Block01472.verified
private theorem span1536_128 : FullGraph.Interval 1536 128 :=
  FullGraph.join (a := 64) (b := 64) FullGraph.Block01536.verified FullGraph.Block01600.verified
private theorem span1664_128 : FullGraph.Interval 1664 128 :=
  FullGraph.join (a := 64) (b := 64) FullGraph.Block01664.verified FullGraph.Block01728.verified
private theorem span1792_128 : FullGraph.Interval 1792 128 :=
  FullGraph.join (a := 64) (b := 64) FullGraph.Block01792.verified FullGraph.Block01856.verified
private theorem span1920_128 : FullGraph.Interval 1920 128 :=
  FullGraph.join (a := 64) (b := 64) FullGraph.Block01920.verified FullGraph.Block01984.verified
private theorem span2048_128 : FullGraph.Interval 2048 128 :=
  FullGraph.join (a := 64) (b := 64) FullGraph.Block02048.verified FullGraph.Block02112.verified
private theorem span2176_128 : FullGraph.Interval 2176 128 :=
  FullGraph.join (a := 64) (b := 64) FullGraph.Block02176.verified FullGraph.Block02240.verified
private theorem span2304_128 : FullGraph.Interval 2304 128 :=
  FullGraph.join (a := 64) (b := 64) FullGraph.Block02304.verified FullGraph.Block02368.verified
private theorem span2432_128 : FullGraph.Interval 2432 128 :=
  FullGraph.join (a := 64) (b := 64) FullGraph.Block02432.verified FullGraph.Block02496.verified
private theorem span2560_128 : FullGraph.Interval 2560 128 :=
  FullGraph.join (a := 64) (b := 64) FullGraph.Block02560.verified FullGraph.Block02624.verified
private theorem span2688_128 : FullGraph.Interval 2688 128 :=
  FullGraph.join (a := 64) (b := 64) FullGraph.Block02688.verified FullGraph.Block02752.verified
private theorem span2816_128 : FullGraph.Interval 2816 128 :=
  FullGraph.join (a := 64) (b := 64) FullGraph.Block02816.verified FullGraph.Block02880.verified
private theorem span2944_128 : FullGraph.Interval 2944 128 :=
  FullGraph.join (a := 64) (b := 64) FullGraph.Block02944.verified FullGraph.Block03008.verified
private theorem span3072_128 : FullGraph.Interval 3072 128 :=
  FullGraph.join (a := 64) (b := 64) FullGraph.Block03072.verified FullGraph.Block03136.verified
private theorem span3200_128 : FullGraph.Interval 3200 128 :=
  FullGraph.join (a := 64) (b := 64) FullGraph.Block03200.verified FullGraph.Block03264.verified
private theorem span3328_128 : FullGraph.Interval 3328 128 :=
  FullGraph.join (a := 64) (b := 64) FullGraph.Block03328.verified FullGraph.Block03392.verified
private theorem span0_256 : FullGraph.Interval 0 256 :=
  FullGraph.join (a := 128) (b := 128) span0_128 span128_128
private theorem span256_256 : FullGraph.Interval 256 256 :=
  FullGraph.join (a := 128) (b := 128) span256_128 span384_128
private theorem span512_256 : FullGraph.Interval 512 256 :=
  FullGraph.join (a := 128) (b := 128) span512_128 span640_128
private theorem span768_256 : FullGraph.Interval 768 256 :=
  FullGraph.join (a := 128) (b := 128) span768_128 span896_128
private theorem span1024_256 : FullGraph.Interval 1024 256 :=
  FullGraph.join (a := 128) (b := 128) span1024_128 span1152_128
private theorem span1280_256 : FullGraph.Interval 1280 256 :=
  FullGraph.join (a := 128) (b := 128) span1280_128 span1408_128
private theorem span1536_256 : FullGraph.Interval 1536 256 :=
  FullGraph.join (a := 128) (b := 128) span1536_128 span1664_128
private theorem span1792_256 : FullGraph.Interval 1792 256 :=
  FullGraph.join (a := 128) (b := 128) span1792_128 span1920_128
private theorem span2048_256 : FullGraph.Interval 2048 256 :=
  FullGraph.join (a := 128) (b := 128) span2048_128 span2176_128
private theorem span2304_256 : FullGraph.Interval 2304 256 :=
  FullGraph.join (a := 128) (b := 128) span2304_128 span2432_128
private theorem span2560_256 : FullGraph.Interval 2560 256 :=
  FullGraph.join (a := 128) (b := 128) span2560_128 span2688_128
private theorem span2816_256 : FullGraph.Interval 2816 256 :=
  FullGraph.join (a := 128) (b := 128) span2816_128 span2944_128
private theorem span3072_256 : FullGraph.Interval 3072 256 :=
  FullGraph.join (a := 128) (b := 128) span3072_128 span3200_128
private theorem span3328_170 : FullGraph.Interval 3328 170 :=
  FullGraph.join (a := 128) (b := 42) span3328_128 FullGraph.Block03456.verified
private theorem span0_512 : FullGraph.Interval 0 512 :=
  FullGraph.join (a := 256) (b := 256) span0_256 span256_256
private theorem span512_512 : FullGraph.Interval 512 512 :=
  FullGraph.join (a := 256) (b := 256) span512_256 span768_256
private theorem span1024_512 : FullGraph.Interval 1024 512 :=
  FullGraph.join (a := 256) (b := 256) span1024_256 span1280_256
private theorem span1536_512 : FullGraph.Interval 1536 512 :=
  FullGraph.join (a := 256) (b := 256) span1536_256 span1792_256
private theorem span2048_512 : FullGraph.Interval 2048 512 :=
  FullGraph.join (a := 256) (b := 256) span2048_256 span2304_256
private theorem span2560_512 : FullGraph.Interval 2560 512 :=
  FullGraph.join (a := 256) (b := 256) span2560_256 span2816_256
private theorem span3072_426 : FullGraph.Interval 3072 426 :=
  FullGraph.join (a := 256) (b := 170) span3072_256 span3328_170
private theorem span0_1024 : FullGraph.Interval 0 1024 :=
  FullGraph.join (a := 512) (b := 512) span0_512 span512_512
private theorem span1024_1024 : FullGraph.Interval 1024 1024 :=
  FullGraph.join (a := 512) (b := 512) span1024_512 span1536_512
private theorem span2048_1024 : FullGraph.Interval 2048 1024 :=
  FullGraph.join (a := 512) (b := 512) span2048_512 span2560_512
private theorem span0_2048 : FullGraph.Interval 0 2048 :=
  FullGraph.join (a := 1024) (b := 1024) span0_1024 span1024_1024
private theorem span2048_1450 : FullGraph.Interval 2048 1450 :=
  FullGraph.join (a := 1024) (b := 426) span2048_1024 span3072_426
private theorem span0_3498 : FullGraph.Interval 0 3498 :=
  FullGraph.join (a := 2048) (b := 1450) span0_2048 span2048_1450
private theorem vertex (i : Nat) (hi : i < 3498) : FullGraph.VertexFacts i :=
  span0_3498 i (Nat.zero_le i) hi

theorem frozenRanks : ∀ i < 3498, checkRank rankToIndex indexToRank degreeAtRank 3498 i = true :=
  fun i hi => (vertex i hi).rank

theorem frozenCells : ∀ i < 3498, ∀ j < 3498,
    (rowAtRank i).testBit j = edge ballAt rankToIndex i j := by
  intro i hi j hj
  obtain ⟨os, ok, fit⟩ := (vertex i hi).outputs
  refine FrozenIncidence.row_sound ok ?_ hj
  intro o ho
  have bound : o < 512 := of_decide_eq_true (List.all_eq_true.mp fit o ho)
  exact (vertex j hj).incidence o bound

#check frozenCells
#print axioms frozenCells
#check frozenRanks
#print axioms frozenRanks

end BinaryDeletion.Frozen.BD01
