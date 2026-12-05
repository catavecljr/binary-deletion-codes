import FrozenBD01Routes

namespace BinaryDeletion.Frozen.BD01

open BinaryDeletion.Frozen.Coverage
set_option maxHeartbeats 0
set_option maxRecDepth 64000

theorem rowFrom1792 : Span rowPredicate 1792 64 := by
  apply span_of_check
  decide +kernel

theorem rowFrom1856 : Span rowPredicate 1856 64 := by
  apply span_of_check
  decide +kernel

theorem rowFrom1920 : Span rowPredicate 1920 64 := by
  apply span_of_check
  decide +kernel

theorem rowFrom1984 : Span rowPredicate 1984 64 := by
  apply span_of_check
  decide +kernel

end BinaryDeletion.Frozen.BD01
