import FrozenBD01Routes

namespace BinaryDeletion.Frozen.BD01

open BinaryDeletion.Frozen.Coverage
set_option maxHeartbeats 0
set_option maxRecDepth 64000

theorem rowFrom512 : Span rowPredicate 512 64 := by
  apply span_of_check
  decide +kernel

theorem rowFrom576 : Span rowPredicate 576 64 := by
  apply span_of_check
  decide +kernel

theorem rowFrom640 : Span rowPredicate 640 64 := by
  apply span_of_check
  decide +kernel

theorem rowFrom704 : Span rowPredicate 704 64 := by
  apply span_of_check
  decide +kernel

end BinaryDeletion.Frozen.BD01
