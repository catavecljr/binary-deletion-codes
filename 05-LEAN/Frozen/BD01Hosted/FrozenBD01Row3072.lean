import FrozenBD01Routes

namespace BinaryDeletion.Frozen.BD01

open BinaryDeletion.Frozen.Coverage
set_option maxHeartbeats 0
set_option maxRecDepth 64000

theorem rowFrom3072 : Span rowPredicate 3072 64 := by
  apply span_of_check
  decide +kernel

theorem rowFrom3136 : Span rowPredicate 3136 64 := by
  apply span_of_check
  decide +kernel

theorem rowFrom3200 : Span rowPredicate 3200 64 := by
  apply span_of_check
  decide +kernel

theorem rowFrom3264 : Span rowPredicate 3264 64 := by
  apply span_of_check
  decide +kernel

end BinaryDeletion.Frozen.BD01
