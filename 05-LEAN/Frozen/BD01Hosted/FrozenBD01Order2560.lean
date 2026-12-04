import FrozenBD01Routes

namespace BinaryDeletion.Frozen.BD01

open BinaryDeletion.Frozen.Coverage
set_option maxHeartbeats 0
set_option maxRecDepth 64000

theorem orderFrom2560 : Span orderPredicate 2560 64 := by
  apply span_of_check
  decide +kernel

theorem orderFrom2624 : Span orderPredicate 2624 64 := by
  apply span_of_check
  decide +kernel

theorem orderFrom2688 : Span orderPredicate 2688 64 := by
  apply span_of_check
  decide +kernel

theorem orderFrom2752 : Span orderPredicate 2752 64 := by
  apply span_of_check
  decide +kernel

end BinaryDeletion.Frozen.BD01
