import FrozenBD01Routes

namespace BinaryDeletion.Frozen.BD01

open BinaryDeletion.Frozen.Coverage
set_option maxHeartbeats 0
set_option maxRecDepth 64000

theorem orderFrom512 : Span orderPredicate 512 64 := by
  apply span_of_check
  decide +kernel

theorem orderFrom576 : Span orderPredicate 576 64 := by
  apply span_of_check
  decide +kernel

theorem orderFrom640 : Span orderPredicate 640 64 := by
  apply span_of_check
  decide +kernel

theorem orderFrom704 : Span orderPredicate 704 64 := by
  apply span_of_check
  decide +kernel

end BinaryDeletion.Frozen.BD01
