import FrozenBD01Routes

namespace BinaryDeletion.Frozen.BD01

open BinaryDeletion.Frozen.Coverage
set_option maxHeartbeats 0
set_option maxRecDepth 64000

theorem rowFrom2560 : Span rowPredicate 2560 64 := by
  apply span_of_check
  decide +kernel

theorem rowFrom2624 : Span rowPredicate 2624 64 := by
  apply span_of_check
  decide +kernel

theorem rowFrom2688 : Span rowPredicate 2688 64 := by
  apply span_of_check
  decide +kernel

theorem rowFrom2752 : Span rowPredicate 2752 64 := by
  apply span_of_check
  decide +kernel

end BinaryDeletion.Frozen.BD01
