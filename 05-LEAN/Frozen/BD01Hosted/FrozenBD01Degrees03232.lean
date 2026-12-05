import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck3232 : Span degreeCountOK 3232 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3236 : Span degreeCountOK 3236 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3240 : Span degreeCountOK 3240 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3244 : Span degreeCountOK 3244 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3248 : Span degreeCountOK 3248 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3252 : Span degreeCountOK 3252 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3256 : Span degreeCountOK 3256 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3260 : Span degreeCountOK 3260 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval3232x8 : Span degreeCountOK 3232 8 :=
  span_append (start := 3232) (lenA := 4) (lenB := 4) degreeCheck3232 degreeCheck3236
private theorem degreeInterval3240x8 : Span degreeCountOK 3240 8 :=
  span_append (start := 3240) (lenA := 4) (lenB := 4) degreeCheck3240 degreeCheck3244
private theorem degreeInterval3248x8 : Span degreeCountOK 3248 8 :=
  span_append (start := 3248) (lenA := 4) (lenB := 4) degreeCheck3248 degreeCheck3252
private theorem degreeInterval3256x8 : Span degreeCountOK 3256 8 :=
  span_append (start := 3256) (lenA := 4) (lenB := 4) degreeCheck3256 degreeCheck3260
private theorem degreeInterval3232x16 : Span degreeCountOK 3232 16 :=
  span_append (start := 3232) (lenA := 8) (lenB := 8) degreeInterval3232x8 degreeInterval3240x8
private theorem degreeInterval3248x16 : Span degreeCountOK 3248 16 :=
  span_append (start := 3248) (lenA := 8) (lenB := 8) degreeInterval3248x8 degreeInterval3256x8
private theorem degreeInterval3232x32 : Span degreeCountOK 3232 32 :=
  span_append (start := 3232) (lenA := 16) (lenB := 16) degreeInterval3232x16 degreeInterval3248x16
theorem degreeBlock3232 : Span degreeCountOK 3232 32 := degreeInterval3232x32
end BinaryDeletion.Frozen.BD01
