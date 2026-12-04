import FrozenBD01Routes

namespace BinaryDeletion.Frozen.BD01

open BinaryDeletion.Frozen.Coverage
set_option maxHeartbeats 0
set_option maxRecDepth 64000

theorem wordFrom3328 : Span wordPredicate 3328 64 := by
  apply span_of_check
  decide +kernel

theorem wordFrom3392 : Span wordPredicate 3392 64 := by
  apply span_of_check
  decide +kernel

theorem wordFrom3456 : Span wordPredicate 3456 64 := by
  apply span_of_check
  decide +kernel

theorem wordFrom3520 : Span wordPredicate 3520 64 := by
  apply span_of_check
  decide +kernel

end BinaryDeletion.Frozen.BD01
