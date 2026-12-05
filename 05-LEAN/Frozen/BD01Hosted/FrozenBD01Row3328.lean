import FrozenBD01Routes

namespace BinaryDeletion.Frozen.BD01

open BinaryDeletion.Frozen.Coverage
set_option maxHeartbeats 0
set_option maxRecDepth 64000

theorem rowFrom3328 : Span rowPredicate 3328 64 := by
  apply span_of_check
  decide +kernel

theorem rowFrom3392 : Span rowPredicate 3392 64 := by
  apply span_of_check
  decide +kernel

theorem rowFrom3456 : Span rowPredicate 3456 42 := by
  apply span_of_check
  decide +kernel

end BinaryDeletion.Frozen.BD01
