import FrozenBD01Routes

namespace BinaryDeletion.Frozen.BD01

open BinaryDeletion.Frozen.Coverage
set_option maxHeartbeats 0
set_option maxRecDepth 64000

theorem wordFrom1536 : Span wordPredicate 1536 64 := by
  apply span_of_check
  decide +kernel

theorem wordFrom1600 : Span wordPredicate 1600 64 := by
  apply span_of_check
  decide +kernel

theorem wordFrom1664 : Span wordPredicate 1664 64 := by
  apply span_of_check
  decide +kernel

theorem wordFrom1728 : Span wordPredicate 1728 64 := by
  apply span_of_check
  decide +kernel

end BinaryDeletion.Frozen.BD01
