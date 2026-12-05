import FrozenBD01Routes

namespace BinaryDeletion.Frozen.BD01

open BinaryDeletion.Frozen.Coverage
set_option maxHeartbeats 0
set_option maxRecDepth 64000

theorem rowFrom2048 : Span rowPredicate 2048 64 := by
  apply span_of_check
  decide +kernel

theorem rowFrom2112 : Span rowPredicate 2112 64 := by
  apply span_of_check
  decide +kernel

theorem rowFrom2176 : Span rowPredicate 2176 64 := by
  apply span_of_check
  decide +kernel

theorem rowFrom2240 : Span rowPredicate 2240 64 := by
  apply span_of_check
  decide +kernel

end BinaryDeletion.Frozen.BD01
