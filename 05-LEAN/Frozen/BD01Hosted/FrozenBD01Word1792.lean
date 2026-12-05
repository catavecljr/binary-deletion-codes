import FrozenBD01Routes

namespace BinaryDeletion.Frozen.BD01

open BinaryDeletion.Frozen.Coverage
set_option maxHeartbeats 0
set_option maxRecDepth 64000

theorem wordFrom1792 : Span wordPredicate 1792 64 := by
  apply span_of_check
  decide +kernel

theorem wordFrom1856 : Span wordPredicate 1856 64 := by
  apply span_of_check
  decide +kernel

theorem wordFrom1920 : Span wordPredicate 1920 64 := by
  apply span_of_check
  decide +kernel

theorem wordFrom1984 : Span wordPredicate 1984 64 := by
  apply span_of_check
  decide +kernel

end BinaryDeletion.Frozen.BD01
