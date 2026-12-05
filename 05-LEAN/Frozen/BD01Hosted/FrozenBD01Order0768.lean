import FrozenBD01Routes

namespace BinaryDeletion.Frozen.BD01

open BinaryDeletion.Frozen.Coverage
set_option maxHeartbeats 0
set_option maxRecDepth 64000

theorem orderFrom768 : Span orderPredicate 768 64 := by
  apply span_of_check
  decide +kernel

theorem orderFrom832 : Span orderPredicate 832 64 := by
  apply span_of_check
  decide +kernel

theorem orderFrom896 : Span orderPredicate 896 64 := by
  apply span_of_check
  decide +kernel

theorem orderFrom960 : Span orderPredicate 960 64 := by
  apply span_of_check
  decide +kernel

end BinaryDeletion.Frozen.BD01
