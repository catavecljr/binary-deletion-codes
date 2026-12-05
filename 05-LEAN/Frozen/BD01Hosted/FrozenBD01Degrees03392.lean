import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck3392 : Span degreeCountOK 3392 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3396 : Span degreeCountOK 3396 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3400 : Span degreeCountOK 3400 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3404 : Span degreeCountOK 3404 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3408 : Span degreeCountOK 3408 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3412 : Span degreeCountOK 3412 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3416 : Span degreeCountOK 3416 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3420 : Span degreeCountOK 3420 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval3392x8 : Span degreeCountOK 3392 8 :=
  span_append (start := 3392) (lenA := 4) (lenB := 4) degreeCheck3392 degreeCheck3396
private theorem degreeInterval3400x8 : Span degreeCountOK 3400 8 :=
  span_append (start := 3400) (lenA := 4) (lenB := 4) degreeCheck3400 degreeCheck3404
private theorem degreeInterval3408x8 : Span degreeCountOK 3408 8 :=
  span_append (start := 3408) (lenA := 4) (lenB := 4) degreeCheck3408 degreeCheck3412
private theorem degreeInterval3416x8 : Span degreeCountOK 3416 8 :=
  span_append (start := 3416) (lenA := 4) (lenB := 4) degreeCheck3416 degreeCheck3420
private theorem degreeInterval3392x16 : Span degreeCountOK 3392 16 :=
  span_append (start := 3392) (lenA := 8) (lenB := 8) degreeInterval3392x8 degreeInterval3400x8
private theorem degreeInterval3408x16 : Span degreeCountOK 3408 16 :=
  span_append (start := 3408) (lenA := 8) (lenB := 8) degreeInterval3408x8 degreeInterval3416x8
private theorem degreeInterval3392x32 : Span degreeCountOK 3392 32 :=
  span_append (start := 3392) (lenA := 16) (lenB := 16) degreeInterval3392x16 degreeInterval3408x16
theorem degreeBlock3392 : Span degreeCountOK 3392 32 := degreeInterval3392x32
end BinaryDeletion.Frozen.BD01
