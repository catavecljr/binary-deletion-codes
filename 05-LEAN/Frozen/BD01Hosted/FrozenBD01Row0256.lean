import FrozenBD01Routes

namespace BinaryDeletion.Frozen.BD01

open BinaryDeletion.Frozen.Coverage
set_option maxHeartbeats 0
set_option maxRecDepth 64000

theorem rowFrom256 : Span rowPredicate 256 64 := by
  apply span_of_check
  decide +kernel

theorem rowFrom320 : Span rowPredicate 320 64 := by
  apply span_of_check
  decide +kernel

theorem rowFrom384 : Span rowPredicate 384 64 := by
  apply span_of_check
  decide +kernel

theorem rowFrom448 : Span rowPredicate 448 64 := by
  apply span_of_check
  decide +kernel

end BinaryDeletion.Frozen.BD01
