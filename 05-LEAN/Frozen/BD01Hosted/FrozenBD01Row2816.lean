import FrozenBD01Routes

namespace BinaryDeletion.Frozen.BD01

open BinaryDeletion.Frozen.Coverage
set_option maxHeartbeats 0
set_option maxRecDepth 64000

theorem rowFrom2816 : Span rowPredicate 2816 64 := by
  apply span_of_check
  decide +kernel

theorem rowFrom2880 : Span rowPredicate 2880 64 := by
  apply span_of_check
  decide +kernel

theorem rowFrom2944 : Span rowPredicate 2944 64 := by
  apply span_of_check
  decide +kernel

theorem rowFrom3008 : Span rowPredicate 3008 64 := by
  apply span_of_check
  decide +kernel

end BinaryDeletion.Frozen.BD01
