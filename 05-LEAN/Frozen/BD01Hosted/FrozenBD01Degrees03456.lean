import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck3456 : Span degreeCountOK 3456 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3460 : Span degreeCountOK 3460 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3464 : Span degreeCountOK 3464 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3468 : Span degreeCountOK 3468 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3472 : Span degreeCountOK 3472 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3476 : Span degreeCountOK 3476 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3480 : Span degreeCountOK 3480 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3484 : Span degreeCountOK 3484 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval3456x8 : Span degreeCountOK 3456 8 :=
  span_append (start := 3456) (lenA := 4) (lenB := 4) degreeCheck3456 degreeCheck3460
private theorem degreeInterval3464x8 : Span degreeCountOK 3464 8 :=
  span_append (start := 3464) (lenA := 4) (lenB := 4) degreeCheck3464 degreeCheck3468
private theorem degreeInterval3472x8 : Span degreeCountOK 3472 8 :=
  span_append (start := 3472) (lenA := 4) (lenB := 4) degreeCheck3472 degreeCheck3476
private theorem degreeInterval3480x8 : Span degreeCountOK 3480 8 :=
  span_append (start := 3480) (lenA := 4) (lenB := 4) degreeCheck3480 degreeCheck3484
private theorem degreeInterval3456x16 : Span degreeCountOK 3456 16 :=
  span_append (start := 3456) (lenA := 8) (lenB := 8) degreeInterval3456x8 degreeInterval3464x8
private theorem degreeInterval3472x16 : Span degreeCountOK 3472 16 :=
  span_append (start := 3472) (lenA := 8) (lenB := 8) degreeInterval3472x8 degreeInterval3480x8
private theorem degreeInterval3456x32 : Span degreeCountOK 3456 32 :=
  span_append (start := 3456) (lenA := 16) (lenB := 16) degreeInterval3456x16 degreeInterval3472x16
theorem degreeBlock3456 : Span degreeCountOK 3456 32 := degreeInterval3456x32
end BinaryDeletion.Frozen.BD01
