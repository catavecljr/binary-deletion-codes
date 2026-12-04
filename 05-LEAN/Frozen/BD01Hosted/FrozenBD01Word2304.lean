import FrozenBD01Routes

namespace BinaryDeletion.Frozen.BD01

open BinaryDeletion.Frozen.Coverage
set_option maxHeartbeats 0
set_option maxRecDepth 64000

theorem wordFrom2304 : Span wordPredicate 2304 64 := by
  apply span_of_check
  decide +kernel

theorem wordFrom2368 : Span wordPredicate 2368 64 := by
  apply span_of_check
  decide +kernel

theorem wordFrom2432 : Span wordPredicate 2432 64 := by
  apply span_of_check
  decide +kernel

theorem wordFrom2496 : Span wordPredicate 2496 64 := by
  apply span_of_check
  decide +kernel

end BinaryDeletion.Frozen.BD01
