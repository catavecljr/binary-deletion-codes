import FrozenBD01Routes

namespace BinaryDeletion.Frozen.BD01

open BinaryDeletion.Frozen.Coverage
set_option maxHeartbeats 0
set_option maxRecDepth 64000

theorem orderFrom2048 : Span orderPredicate 2048 64 := by
  apply span_of_check
  decide +kernel

theorem orderFrom2112 : Span orderPredicate 2112 64 := by
  apply span_of_check
  decide +kernel

theorem orderFrom2176 : Span orderPredicate 2176 64 := by
  apply span_of_check
  decide +kernel

theorem orderFrom2240 : Span orderPredicate 2240 64 := by
  apply span_of_check
  decide +kernel

end BinaryDeletion.Frozen.BD01
