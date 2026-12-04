import FrozenBD01Routes

namespace BinaryDeletion.Frozen.BD01

open BinaryDeletion.Frozen.Coverage
set_option maxHeartbeats 0
set_option maxRecDepth 64000

theorem rowFrom1536 : Span rowPredicate 1536 64 := by
  apply span_of_check
  decide +kernel

theorem rowFrom1600 : Span rowPredicate 1600 64 := by
  apply span_of_check
  decide +kernel

theorem rowFrom1664 : Span rowPredicate 1664 64 := by
  apply span_of_check
  decide +kernel

theorem rowFrom1728 : Span rowPredicate 1728 64 := by
  apply span_of_check
  decide +kernel

end BinaryDeletion.Frozen.BD01
