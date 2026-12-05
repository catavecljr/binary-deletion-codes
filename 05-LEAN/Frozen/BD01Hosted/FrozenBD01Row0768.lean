import FrozenBD01Routes

namespace BinaryDeletion.Frozen.BD01

open BinaryDeletion.Frozen.Coverage
set_option maxHeartbeats 0
set_option maxRecDepth 64000

theorem rowFrom768 : Span rowPredicate 768 64 := by
  apply span_of_check
  decide +kernel

theorem rowFrom832 : Span rowPredicate 832 64 := by
  apply span_of_check
  decide +kernel

theorem rowFrom896 : Span rowPredicate 896 64 := by
  apply span_of_check
  decide +kernel

theorem rowFrom960 : Span rowPredicate 960 64 := by
  apply span_of_check
  decide +kernel

end BinaryDeletion.Frozen.BD01
