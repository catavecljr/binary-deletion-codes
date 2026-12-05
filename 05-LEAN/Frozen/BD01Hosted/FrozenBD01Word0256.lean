import FrozenBD01Routes

namespace BinaryDeletion.Frozen.BD01

open BinaryDeletion.Frozen.Coverage
set_option maxHeartbeats 0
set_option maxRecDepth 64000

theorem wordFrom256 : Span wordPredicate 256 64 := by
  apply span_of_check
  decide +kernel

theorem wordFrom320 : Span wordPredicate 320 64 := by
  apply span_of_check
  decide +kernel

theorem wordFrom384 : Span wordPredicate 384 64 := by
  apply span_of_check
  decide +kernel

theorem wordFrom448 : Span wordPredicate 448 64 := by
  apply span_of_check
  decide +kernel

end BinaryDeletion.Frozen.BD01
