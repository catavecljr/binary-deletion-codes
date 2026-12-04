import FrozenBD01Routes

namespace BinaryDeletion.Frozen.BD01

open BinaryDeletion.Frozen.Coverage
set_option maxHeartbeats 0
set_option maxRecDepth 64000

theorem orderFrom2304 : Span orderPredicate 2304 64 := by
  apply span_of_check
  decide +kernel

theorem orderFrom2368 : Span orderPredicate 2368 64 := by
  apply span_of_check
  decide +kernel

theorem orderFrom2432 : Span orderPredicate 2432 64 := by
  apply span_of_check
  decide +kernel

theorem orderFrom2496 : Span orderPredicate 2496 64 := by
  apply span_of_check
  decide +kernel

end BinaryDeletion.Frozen.BD01
