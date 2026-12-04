import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck3360 : Span degreeCountOK 3360 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3364 : Span degreeCountOK 3364 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3368 : Span degreeCountOK 3368 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3372 : Span degreeCountOK 3372 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3376 : Span degreeCountOK 3376 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3380 : Span degreeCountOK 3380 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3384 : Span degreeCountOK 3384 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3388 : Span degreeCountOK 3388 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval3360x8 : Span degreeCountOK 3360 8 :=
  span_append (start := 3360) (lenA := 4) (lenB := 4) degreeCheck3360 degreeCheck3364
private theorem degreeInterval3368x8 : Span degreeCountOK 3368 8 :=
  span_append (start := 3368) (lenA := 4) (lenB := 4) degreeCheck3368 degreeCheck3372
private theorem degreeInterval3376x8 : Span degreeCountOK 3376 8 :=
  span_append (start := 3376) (lenA := 4) (lenB := 4) degreeCheck3376 degreeCheck3380
private theorem degreeInterval3384x8 : Span degreeCountOK 3384 8 :=
  span_append (start := 3384) (lenA := 4) (lenB := 4) degreeCheck3384 degreeCheck3388
private theorem degreeInterval3360x16 : Span degreeCountOK 3360 16 :=
  span_append (start := 3360) (lenA := 8) (lenB := 8) degreeInterval3360x8 degreeInterval3368x8
private theorem degreeInterval3376x16 : Span degreeCountOK 3376 16 :=
  span_append (start := 3376) (lenA := 8) (lenB := 8) degreeInterval3376x8 degreeInterval3384x8
private theorem degreeInterval3360x32 : Span degreeCountOK 3360 32 :=
  span_append (start := 3360) (lenA := 16) (lenB := 16) degreeInterval3360x16 degreeInterval3376x16
theorem degreeBlock3360 : Span degreeCountOK 3360 32 := degreeInterval3360x32
end BinaryDeletion.Frozen.BD01
