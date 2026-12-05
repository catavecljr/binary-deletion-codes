import FrozenBD01Routes

namespace BinaryDeletion.Frozen.BD01

open BinaryDeletion.Frozen.Coverage
set_option maxHeartbeats 0
set_option maxRecDepth 64000

theorem wordFrom3072 : Span wordPredicate 3072 64 := by
  apply span_of_check
  decide +kernel

theorem wordFrom3136 : Span wordPredicate 3136 64 := by
  apply span_of_check
  decide +kernel

theorem wordFrom3200 : Span wordPredicate 3200 64 := by
  apply span_of_check
  decide +kernel

theorem wordFrom3264 : Span wordPredicate 3264 64 := by
  apply span_of_check
  decide +kernel

end BinaryDeletion.Frozen.BD01
