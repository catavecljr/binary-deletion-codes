import FrozenBD01Routes

namespace BinaryDeletion.Frozen.BD01

open BinaryDeletion.Frozen.Coverage
set_option maxHeartbeats 0
set_option maxRecDepth 64000

theorem orderFrom1536 : Span orderPredicate 1536 64 := by
  apply span_of_check
  decide +kernel

theorem orderFrom1600 : Span orderPredicate 1600 64 := by
  apply span_of_check
  decide +kernel

theorem orderFrom1664 : Span orderPredicate 1664 64 := by
  apply span_of_check
  decide +kernel

theorem orderFrom1728 : Span orderPredicate 1728 64 := by
  apply span_of_check
  decide +kernel

end BinaryDeletion.Frozen.BD01
