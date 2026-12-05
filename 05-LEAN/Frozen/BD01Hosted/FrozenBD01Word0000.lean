import FrozenBD01Routes

namespace BinaryDeletion.Frozen.BD01

open BinaryDeletion.Frozen.Coverage
set_option maxHeartbeats 0
set_option maxRecDepth 64000

theorem wordFrom0 : Span wordPredicate 0 64 := by
  apply span_of_check
  decide +kernel

theorem wordFrom64 : Span wordPredicate 64 64 := by
  apply span_of_check
  decide +kernel

theorem wordFrom128 : Span wordPredicate 128 64 := by
  apply span_of_check
  decide +kernel

theorem wordFrom192 : Span wordPredicate 192 64 := by
  apply span_of_check
  decide +kernel

end BinaryDeletion.Frozen.BD01
