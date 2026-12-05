import FrozenBD01Routes

namespace BinaryDeletion.Frozen.BD01

open BinaryDeletion.Frozen.Coverage
set_option maxHeartbeats 0
set_option maxRecDepth 64000

theorem wordFrom2560 : Span wordPredicate 2560 64 := by
  apply span_of_check
  decide +kernel

theorem wordFrom2624 : Span wordPredicate 2624 64 := by
  apply span_of_check
  decide +kernel

theorem wordFrom2688 : Span wordPredicate 2688 64 := by
  apply span_of_check
  decide +kernel

theorem wordFrom2752 : Span wordPredicate 2752 64 := by
  apply span_of_check
  decide +kernel

end BinaryDeletion.Frozen.BD01
