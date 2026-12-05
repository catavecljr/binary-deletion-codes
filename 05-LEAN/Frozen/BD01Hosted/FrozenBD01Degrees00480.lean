import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck480 : Span degreeCountOK 480 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck484 : Span degreeCountOK 484 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck488 : Span degreeCountOK 488 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck492 : Span degreeCountOK 492 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck496 : Span degreeCountOK 496 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck500 : Span degreeCountOK 500 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck504 : Span degreeCountOK 504 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck508 : Span degreeCountOK 508 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval480x8 : Span degreeCountOK 480 8 :=
  span_append (start := 480) (lenA := 4) (lenB := 4) degreeCheck480 degreeCheck484
private theorem degreeInterval488x8 : Span degreeCountOK 488 8 :=
  span_append (start := 488) (lenA := 4) (lenB := 4) degreeCheck488 degreeCheck492
private theorem degreeInterval496x8 : Span degreeCountOK 496 8 :=
  span_append (start := 496) (lenA := 4) (lenB := 4) degreeCheck496 degreeCheck500
private theorem degreeInterval504x8 : Span degreeCountOK 504 8 :=
  span_append (start := 504) (lenA := 4) (lenB := 4) degreeCheck504 degreeCheck508
private theorem degreeInterval480x16 : Span degreeCountOK 480 16 :=
  span_append (start := 480) (lenA := 8) (lenB := 8) degreeInterval480x8 degreeInterval488x8
private theorem degreeInterval496x16 : Span degreeCountOK 496 16 :=
  span_append (start := 496) (lenA := 8) (lenB := 8) degreeInterval496x8 degreeInterval504x8
private theorem degreeInterval480x32 : Span degreeCountOK 480 32 :=
  span_append (start := 480) (lenA := 16) (lenB := 16) degreeInterval480x16 degreeInterval496x16
theorem degreeBlock480 : Span degreeCountOK 480 32 := degreeInterval480x32
end BinaryDeletion.Frozen.BD01
