import FrozenBD01Routes

namespace BinaryDeletion.Frozen.BD01

open BinaryDeletion.Frozen.Coverage
set_option maxHeartbeats 0
set_option maxRecDepth 64000

theorem orderFrom1792 : Span orderPredicate 1792 64 := by
  apply span_of_check
  decide +kernel

theorem orderFrom1856 : Span orderPredicate 1856 64 := by
  apply span_of_check
  decide +kernel

theorem orderFrom1920 : Span orderPredicate 1920 64 := by
  apply span_of_check
  decide +kernel

theorem orderFrom1984 : Span orderPredicate 1984 64 := by
  apply span_of_check
  decide +kernel

end BinaryDeletion.Frozen.BD01
