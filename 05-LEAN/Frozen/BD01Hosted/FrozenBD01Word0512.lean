import FrozenBD01Routes

namespace BinaryDeletion.Frozen.BD01

open BinaryDeletion.Frozen.Coverage
set_option maxHeartbeats 0
set_option maxRecDepth 64000

theorem wordFrom512 : Span wordPredicate 512 64 := by
  apply span_of_check
  decide +kernel

theorem wordFrom576 : Span wordPredicate 576 64 := by
  apply span_of_check
  decide +kernel

theorem wordFrom640 : Span wordPredicate 640 64 := by
  apply span_of_check
  decide +kernel

theorem wordFrom704 : Span wordPredicate 704 64 := by
  apply span_of_check
  decide +kernel

end BinaryDeletion.Frozen.BD01
