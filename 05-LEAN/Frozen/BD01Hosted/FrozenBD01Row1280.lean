import FrozenBD01Routes

namespace BinaryDeletion.Frozen.BD01

open BinaryDeletion.Frozen.Coverage
set_option maxHeartbeats 0
set_option maxRecDepth 64000

theorem rowFrom1280 : Span rowPredicate 1280 64 := by
  apply span_of_check
  decide +kernel

theorem rowFrom1344 : Span rowPredicate 1344 64 := by
  apply span_of_check
  decide +kernel

theorem rowFrom1408 : Span rowPredicate 1408 64 := by
  apply span_of_check
  decide +kernel

theorem rowFrom1472 : Span rowPredicate 1472 64 := by
  apply span_of_check
  decide +kernel

end BinaryDeletion.Frozen.BD01
