import FrozenBD01Routes

namespace BinaryDeletion.Frozen.BD01

open BinaryDeletion.Frozen.Coverage
set_option maxHeartbeats 0
set_option maxRecDepth 64000

theorem orderFrom1024 : Span orderPredicate 1024 64 := by
  apply span_of_check
  decide +kernel

theorem orderFrom1088 : Span orderPredicate 1088 64 := by
  apply span_of_check
  decide +kernel

theorem orderFrom1152 : Span orderPredicate 1152 64 := by
  apply span_of_check
  decide +kernel

theorem orderFrom1216 : Span orderPredicate 1216 64 := by
  apply span_of_check
  decide +kernel

end BinaryDeletion.Frozen.BD01
