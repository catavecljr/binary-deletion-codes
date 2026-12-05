import FrozenBD01Routes

namespace BinaryDeletion.Frozen.BD01

open BinaryDeletion.Frozen.Coverage
set_option maxHeartbeats 0
set_option maxRecDepth 64000

theorem rowFrom2304 : Span rowPredicate 2304 64 := by
  apply span_of_check
  decide +kernel

theorem rowFrom2368 : Span rowPredicate 2368 64 := by
  apply span_of_check
  decide +kernel

theorem rowFrom2432 : Span rowPredicate 2432 64 := by
  apply span_of_check
  decide +kernel

theorem rowFrom2496 : Span rowPredicate 2496 64 := by
  apply span_of_check
  decide +kernel

end BinaryDeletion.Frozen.BD01
