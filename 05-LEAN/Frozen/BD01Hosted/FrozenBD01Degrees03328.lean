import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck3328 : Span degreeCountOK 3328 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3332 : Span degreeCountOK 3332 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3336 : Span degreeCountOK 3336 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3340 : Span degreeCountOK 3340 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3344 : Span degreeCountOK 3344 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3348 : Span degreeCountOK 3348 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3352 : Span degreeCountOK 3352 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3356 : Span degreeCountOK 3356 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval3328x8 : Span degreeCountOK 3328 8 :=
  span_append (start := 3328) (lenA := 4) (lenB := 4) degreeCheck3328 degreeCheck3332
private theorem degreeInterval3336x8 : Span degreeCountOK 3336 8 :=
  span_append (start := 3336) (lenA := 4) (lenB := 4) degreeCheck3336 degreeCheck3340
private theorem degreeInterval3344x8 : Span degreeCountOK 3344 8 :=
  span_append (start := 3344) (lenA := 4) (lenB := 4) degreeCheck3344 degreeCheck3348
private theorem degreeInterval3352x8 : Span degreeCountOK 3352 8 :=
  span_append (start := 3352) (lenA := 4) (lenB := 4) degreeCheck3352 degreeCheck3356
private theorem degreeInterval3328x16 : Span degreeCountOK 3328 16 :=
  span_append (start := 3328) (lenA := 8) (lenB := 8) degreeInterval3328x8 degreeInterval3336x8
private theorem degreeInterval3344x16 : Span degreeCountOK 3344 16 :=
  span_append (start := 3344) (lenA := 8) (lenB := 8) degreeInterval3344x8 degreeInterval3352x8
private theorem degreeInterval3328x32 : Span degreeCountOK 3328 32 :=
  span_append (start := 3328) (lenA := 16) (lenB := 16) degreeInterval3328x16 degreeInterval3344x16
theorem degreeBlock3328 : Span degreeCountOK 3328 32 := degreeInterval3328x32
end BinaryDeletion.Frozen.BD01
