import FrozenBD01Routes

namespace BinaryDeletion.Frozen.BD01

open BinaryDeletion.Frozen.Coverage
set_option maxHeartbeats 0
set_option maxRecDepth 64000

theorem wordFrom1024 : Span wordPredicate 1024 64 := by
  apply span_of_check
  decide +kernel

theorem wordFrom1088 : Span wordPredicate 1088 64 := by
  apply span_of_check
  decide +kernel

theorem wordFrom1152 : Span wordPredicate 1152 64 := by
  apply span_of_check
  decide +kernel

theorem wordFrom1216 : Span wordPredicate 1216 64 := by
  apply span_of_check
  decide +kernel

end BinaryDeletion.Frozen.BD01
