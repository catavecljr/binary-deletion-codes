import FrozenBD01Routes

namespace BinaryDeletion.Frozen.BD01

open BinaryDeletion.Frozen.Coverage
set_option maxHeartbeats 0
set_option maxRecDepth 64000

theorem orderFrom3328 : Span orderPredicate 3328 64 := by
  apply span_of_check
  decide +kernel

theorem orderFrom3392 : Span orderPredicate 3392 64 := by
  apply span_of_check
  decide +kernel

theorem orderFrom3456 : Span orderPredicate 3456 41 := by
  apply span_of_check
  decide +kernel

end BinaryDeletion.Frozen.BD01
