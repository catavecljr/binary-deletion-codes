import FrozenBD01Routes

namespace BinaryDeletion.Frozen.BD01

open BinaryDeletion.Frozen.Coverage
set_option maxHeartbeats 0
set_option maxRecDepth 64000

theorem wordFrom3840 : Span wordPredicate 3840 64 := by
  apply span_of_check
  decide +kernel

theorem wordFrom3904 : Span wordPredicate 3904 64 := by
  apply span_of_check
  decide +kernel

theorem wordFrom3968 : Span wordPredicate 3968 64 := by
  apply span_of_check
  decide +kernel

theorem wordFrom4032 : Span wordPredicate 4032 64 := by
  apply span_of_check
  decide +kernel

end BinaryDeletion.Frozen.BD01
