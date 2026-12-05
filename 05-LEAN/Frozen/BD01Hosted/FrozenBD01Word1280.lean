import FrozenBD01Routes

namespace BinaryDeletion.Frozen.BD01

open BinaryDeletion.Frozen.Coverage
set_option maxHeartbeats 0
set_option maxRecDepth 64000

theorem wordFrom1280 : Span wordPredicate 1280 64 := by
  apply span_of_check
  decide +kernel

theorem wordFrom1344 : Span wordPredicate 1344 64 := by
  apply span_of_check
  decide +kernel

theorem wordFrom1408 : Span wordPredicate 1408 64 := by
  apply span_of_check
  decide +kernel

theorem wordFrom1472 : Span wordPredicate 1472 64 := by
  apply span_of_check
  decide +kernel

end BinaryDeletion.Frozen.BD01
