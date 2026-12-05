import FrozenBD01Routes

namespace BinaryDeletion.Frozen.BD01

open BinaryDeletion.Frozen.Coverage
set_option maxHeartbeats 0
set_option maxRecDepth 64000

theorem orderFrom2816 : Span orderPredicate 2816 64 := by
  apply span_of_check
  decide +kernel

theorem orderFrom2880 : Span orderPredicate 2880 64 := by
  apply span_of_check
  decide +kernel

theorem orderFrom2944 : Span orderPredicate 2944 64 := by
  apply span_of_check
  decide +kernel

theorem orderFrom3008 : Span orderPredicate 3008 64 := by
  apply span_of_check
  decide +kernel

end BinaryDeletion.Frozen.BD01
