import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck3488 : Span degreeCountOK 3488 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3492 : Span degreeCountOK 3492 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3496 : Span degreeCountOK 3496 2 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval3488x8 : Span degreeCountOK 3488 8 :=
  span_append (start := 3488) (lenA := 4) (lenB := 4) degreeCheck3488 degreeCheck3492
private theorem degreeInterval3488x10 : Span degreeCountOK 3488 10 :=
  span_append (start := 3488) (lenA := 8) (lenB := 2) degreeInterval3488x8 degreeCheck3496
theorem degreeBlock3488 : Span degreeCountOK 3488 10 := degreeInterval3488x10
end BinaryDeletion.Frozen.BD01
