import FrozenBD01Routes

namespace BinaryDeletion.Frozen.BD01

open BinaryDeletion.Frozen.Coverage
set_option maxHeartbeats 0
set_option maxRecDepth 64000

theorem wordFrom768 : Span wordPredicate 768 64 := by
  apply span_of_check
  decide +kernel

theorem wordFrom832 : Span wordPredicate 832 64 := by
  apply span_of_check
  decide +kernel

theorem wordFrom896 : Span wordPredicate 896 64 := by
  apply span_of_check
  decide +kernel

theorem wordFrom960 : Span wordPredicate 960 64 := by
  apply span_of_check
  decide +kernel

end BinaryDeletion.Frozen.BD01
