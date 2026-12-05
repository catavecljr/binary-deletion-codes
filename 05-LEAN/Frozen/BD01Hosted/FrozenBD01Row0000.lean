import FrozenBD01Routes

namespace BinaryDeletion.Frozen.BD01

open BinaryDeletion.Frozen.Coverage
set_option maxHeartbeats 0
set_option maxRecDepth 64000

theorem rowFrom0 : Span rowPredicate 0 64 := by
  apply span_of_check
  decide +kernel

theorem rowFrom64 : Span rowPredicate 64 64 := by
  apply span_of_check
  decide +kernel

theorem rowFrom128 : Span rowPredicate 128 64 := by
  apply span_of_check
  decide +kernel

theorem rowFrom192 : Span rowPredicate 192 64 := by
  apply span_of_check
  decide +kernel

end BinaryDeletion.Frozen.BD01
