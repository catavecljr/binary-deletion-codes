import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck3424 : Span degreeCountOK 3424 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3428 : Span degreeCountOK 3428 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3432 : Span degreeCountOK 3432 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3436 : Span degreeCountOK 3436 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3440 : Span degreeCountOK 3440 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3444 : Span degreeCountOK 3444 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3448 : Span degreeCountOK 3448 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3452 : Span degreeCountOK 3452 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval3424x8 : Span degreeCountOK 3424 8 :=
  span_append (start := 3424) (lenA := 4) (lenB := 4) degreeCheck3424 degreeCheck3428
private theorem degreeInterval3432x8 : Span degreeCountOK 3432 8 :=
  span_append (start := 3432) (lenA := 4) (lenB := 4) degreeCheck3432 degreeCheck3436
private theorem degreeInterval3440x8 : Span degreeCountOK 3440 8 :=
  span_append (start := 3440) (lenA := 4) (lenB := 4) degreeCheck3440 degreeCheck3444
private theorem degreeInterval3448x8 : Span degreeCountOK 3448 8 :=
  span_append (start := 3448) (lenA := 4) (lenB := 4) degreeCheck3448 degreeCheck3452
private theorem degreeInterval3424x16 : Span degreeCountOK 3424 16 :=
  span_append (start := 3424) (lenA := 8) (lenB := 8) degreeInterval3424x8 degreeInterval3432x8
private theorem degreeInterval3440x16 : Span degreeCountOK 3440 16 :=
  span_append (start := 3440) (lenA := 8) (lenB := 8) degreeInterval3440x8 degreeInterval3448x8
private theorem degreeInterval3424x32 : Span degreeCountOK 3424 32 :=
  span_append (start := 3424) (lenA := 16) (lenB := 16) degreeInterval3424x16 degreeInterval3440x16
theorem degreeBlock3424 : Span degreeCountOK 3424 32 := degreeInterval3424x32
end BinaryDeletion.Frozen.BD01
