import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck384 : Span degreeCountOK 384 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck388 : Span degreeCountOK 388 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck392 : Span degreeCountOK 392 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck396 : Span degreeCountOK 396 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck400 : Span degreeCountOK 400 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck404 : Span degreeCountOK 404 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck408 : Span degreeCountOK 408 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck412 : Span degreeCountOK 412 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval384x8 : Span degreeCountOK 384 8 :=
  span_append (start := 384) (lenA := 4) (lenB := 4) degreeCheck384 degreeCheck388
private theorem degreeInterval392x8 : Span degreeCountOK 392 8 :=
  span_append (start := 392) (lenA := 4) (lenB := 4) degreeCheck392 degreeCheck396
private theorem degreeInterval400x8 : Span degreeCountOK 400 8 :=
  span_append (start := 400) (lenA := 4) (lenB := 4) degreeCheck400 degreeCheck404
private theorem degreeInterval408x8 : Span degreeCountOK 408 8 :=
  span_append (start := 408) (lenA := 4) (lenB := 4) degreeCheck408 degreeCheck412
private theorem degreeInterval384x16 : Span degreeCountOK 384 16 :=
  span_append (start := 384) (lenA := 8) (lenB := 8) degreeInterval384x8 degreeInterval392x8
private theorem degreeInterval400x16 : Span degreeCountOK 400 16 :=
  span_append (start := 400) (lenA := 8) (lenB := 8) degreeInterval400x8 degreeInterval408x8
private theorem degreeInterval384x32 : Span degreeCountOK 384 32 :=
  span_append (start := 384) (lenA := 16) (lenB := 16) degreeInterval384x16 degreeInterval400x16
theorem degreeBlock384 : Span degreeCountOK 384 32 := degreeInterval384x32
end BinaryDeletion.Frozen.BD01
