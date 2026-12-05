import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck3168 : Span degreeCountOK 3168 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3172 : Span degreeCountOK 3172 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3176 : Span degreeCountOK 3176 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3180 : Span degreeCountOK 3180 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3184 : Span degreeCountOK 3184 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3188 : Span degreeCountOK 3188 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3192 : Span degreeCountOK 3192 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3196 : Span degreeCountOK 3196 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval3168x8 : Span degreeCountOK 3168 8 :=
  span_append (start := 3168) (lenA := 4) (lenB := 4) degreeCheck3168 degreeCheck3172
private theorem degreeInterval3176x8 : Span degreeCountOK 3176 8 :=
  span_append (start := 3176) (lenA := 4) (lenB := 4) degreeCheck3176 degreeCheck3180
private theorem degreeInterval3184x8 : Span degreeCountOK 3184 8 :=
  span_append (start := 3184) (lenA := 4) (lenB := 4) degreeCheck3184 degreeCheck3188
private theorem degreeInterval3192x8 : Span degreeCountOK 3192 8 :=
  span_append (start := 3192) (lenA := 4) (lenB := 4) degreeCheck3192 degreeCheck3196
private theorem degreeInterval3168x16 : Span degreeCountOK 3168 16 :=
  span_append (start := 3168) (lenA := 8) (lenB := 8) degreeInterval3168x8 degreeInterval3176x8
private theorem degreeInterval3184x16 : Span degreeCountOK 3184 16 :=
  span_append (start := 3184) (lenA := 8) (lenB := 8) degreeInterval3184x8 degreeInterval3192x8
private theorem degreeInterval3168x32 : Span degreeCountOK 3168 32 :=
  span_append (start := 3168) (lenA := 16) (lenB := 16) degreeInterval3168x16 degreeInterval3184x16
theorem degreeBlock3168 : Span degreeCountOK 3168 32 := degreeInterval3168x32
end BinaryDeletion.Frozen.BD01
