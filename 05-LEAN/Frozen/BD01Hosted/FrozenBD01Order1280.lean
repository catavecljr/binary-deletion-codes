import FrozenBD01Routes

namespace BinaryDeletion.Frozen.BD01

open BinaryDeletion.Frozen.Coverage
set_option maxHeartbeats 0
set_option maxRecDepth 64000

theorem orderFrom1280 : Span orderPredicate 1280 64 := by
  apply span_of_check
  decide +kernel

theorem orderFrom1344 : Span orderPredicate 1344 64 := by
  apply span_of_check
  decide +kernel

theorem orderFrom1408 : Span orderPredicate 1408 64 := by
  apply span_of_check
  decide +kernel

theorem orderFrom1472 : Span orderPredicate 1472 64 := by
  apply span_of_check
  decide +kernel

end BinaryDeletion.Frozen.BD01
