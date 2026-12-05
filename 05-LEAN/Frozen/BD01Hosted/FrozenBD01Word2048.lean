import FrozenBD01Routes

namespace BinaryDeletion.Frozen.BD01

open BinaryDeletion.Frozen.Coverage
set_option maxHeartbeats 0
set_option maxRecDepth 64000

theorem wordFrom2048 : Span wordPredicate 2048 64 := by
  apply span_of_check
  decide +kernel

theorem wordFrom2112 : Span wordPredicate 2112 64 := by
  apply span_of_check
  decide +kernel

theorem wordFrom2176 : Span wordPredicate 2176 64 := by
  apply span_of_check
  decide +kernel

theorem wordFrom2240 : Span wordPredicate 2240 64 := by
  apply span_of_check
  decide +kernel

end BinaryDeletion.Frozen.BD01
