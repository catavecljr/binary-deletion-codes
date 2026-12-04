import FrozenBD01Routes

namespace BinaryDeletion.Frozen.BD01

open BinaryDeletion.Frozen.Coverage
set_option maxHeartbeats 0
set_option maxRecDepth 64000

theorem wordFrom2816 : Span wordPredicate 2816 64 := by
  apply span_of_check
  decide +kernel

theorem wordFrom2880 : Span wordPredicate 2880 64 := by
  apply span_of_check
  decide +kernel

theorem wordFrom2944 : Span wordPredicate 2944 64 := by
  apply span_of_check
  decide +kernel

theorem wordFrom3008 : Span wordPredicate 3008 64 := by
  apply span_of_check
  decide +kernel

end BinaryDeletion.Frozen.BD01
