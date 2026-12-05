import FrozenBD01Routes

namespace BinaryDeletion.Frozen.BD01

open BinaryDeletion.Frozen.Coverage
set_option maxHeartbeats 0
set_option maxRecDepth 64000

theorem orderFrom3072 : Span orderPredicate 3072 64 := by
  apply span_of_check
  decide +kernel

theorem orderFrom3136 : Span orderPredicate 3136 64 := by
  apply span_of_check
  decide +kernel

theorem orderFrom3200 : Span orderPredicate 3200 64 := by
  apply span_of_check
  decide +kernel

theorem orderFrom3264 : Span orderPredicate 3264 64 := by
  apply span_of_check
  decide +kernel

end BinaryDeletion.Frozen.BD01
