import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck3264 : Span degreeCountOK 3264 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3268 : Span degreeCountOK 3268 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3272 : Span degreeCountOK 3272 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3276 : Span degreeCountOK 3276 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3280 : Span degreeCountOK 3280 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3284 : Span degreeCountOK 3284 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3288 : Span degreeCountOK 3288 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3292 : Span degreeCountOK 3292 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval3264x8 : Span degreeCountOK 3264 8 :=
  span_append (start := 3264) (lenA := 4) (lenB := 4) degreeCheck3264 degreeCheck3268
private theorem degreeInterval3272x8 : Span degreeCountOK 3272 8 :=
  span_append (start := 3272) (lenA := 4) (lenB := 4) degreeCheck3272 degreeCheck3276
private theorem degreeInterval3280x8 : Span degreeCountOK 3280 8 :=
  span_append (start := 3280) (lenA := 4) (lenB := 4) degreeCheck3280 degreeCheck3284
private theorem degreeInterval3288x8 : Span degreeCountOK 3288 8 :=
  span_append (start := 3288) (lenA := 4) (lenB := 4) degreeCheck3288 degreeCheck3292
private theorem degreeInterval3264x16 : Span degreeCountOK 3264 16 :=
  span_append (start := 3264) (lenA := 8) (lenB := 8) degreeInterval3264x8 degreeInterval3272x8
private theorem degreeInterval3280x16 : Span degreeCountOK 3280 16 :=
  span_append (start := 3280) (lenA := 8) (lenB := 8) degreeInterval3280x8 degreeInterval3288x8
private theorem degreeInterval3264x32 : Span degreeCountOK 3264 32 :=
  span_append (start := 3264) (lenA := 16) (lenB := 16) degreeInterval3264x16 degreeInterval3280x16
theorem degreeBlock3264 : Span degreeCountOK 3264 32 := degreeInterval3264x32
end BinaryDeletion.Frozen.BD01
