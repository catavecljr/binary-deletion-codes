import FrozenBD01Routes

namespace BinaryDeletion.Frozen.BD01

open BinaryDeletion.Frozen.Coverage
set_option maxHeartbeats 0
set_option maxRecDepth 64000

theorem orderFrom0 : Span orderPredicate 0 64 := by
  apply span_of_check
  decide +kernel

theorem orderFrom64 : Span orderPredicate 64 64 := by
  apply span_of_check
  decide +kernel

theorem orderFrom128 : Span orderPredicate 128 64 := by
  apply span_of_check
  decide +kernel

theorem orderFrom192 : Span orderPredicate 192 64 := by
  apply span_of_check
  decide +kernel

end BinaryDeletion.Frozen.BD01
