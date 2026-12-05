import FrozenBD01Routes

namespace BinaryDeletion.Frozen.BD01

open BinaryDeletion.Frozen.Coverage
set_option maxHeartbeats 0
set_option maxRecDepth 64000

theorem orderFrom256 : Span orderPredicate 256 64 := by
  apply span_of_check
  decide +kernel

theorem orderFrom320 : Span orderPredicate 320 64 := by
  apply span_of_check
  decide +kernel

theorem orderFrom384 : Span orderPredicate 384 64 := by
  apply span_of_check
  decide +kernel

theorem orderFrom448 : Span orderPredicate 448 64 := by
  apply span_of_check
  decide +kernel

end BinaryDeletion.Frozen.BD01
