import FrozenBD01Routes

namespace BinaryDeletion.Frozen.BD01

open BinaryDeletion.Frozen.Coverage
set_option maxHeartbeats 0
set_option maxRecDepth 64000

theorem wordFrom3584 : Span wordPredicate 3584 64 := by
  apply span_of_check
  decide +kernel

theorem wordFrom3648 : Span wordPredicate 3648 64 := by
  apply span_of_check
  decide +kernel

theorem wordFrom3712 : Span wordPredicate 3712 64 := by
  apply span_of_check
  decide +kernel

theorem wordFrom3776 : Span wordPredicate 3776 64 := by
  apply span_of_check
  decide +kernel

end BinaryDeletion.Frozen.BD01
