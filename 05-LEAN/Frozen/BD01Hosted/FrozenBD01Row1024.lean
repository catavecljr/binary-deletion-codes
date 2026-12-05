import FrozenBD01Routes

namespace BinaryDeletion.Frozen.BD01

open BinaryDeletion.Frozen.Coverage
set_option maxHeartbeats 0
set_option maxRecDepth 64000

theorem rowFrom1024 : Span rowPredicate 1024 64 := by
  apply span_of_check
  decide +kernel

theorem rowFrom1088 : Span rowPredicate 1088 64 := by
  apply span_of_check
  decide +kernel

theorem rowFrom1152 : Span rowPredicate 1152 64 := by
  apply span_of_check
  decide +kernel

theorem rowFrom1216 : Span rowPredicate 1216 64 := by
  apply span_of_check
  decide +kernel

end BinaryDeletion.Frozen.BD01
