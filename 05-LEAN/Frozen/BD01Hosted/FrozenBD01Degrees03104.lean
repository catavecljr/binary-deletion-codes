import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck3104 : Span degreeCountOK 3104 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3108 : Span degreeCountOK 3108 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3112 : Span degreeCountOK 3112 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3116 : Span degreeCountOK 3116 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3120 : Span degreeCountOK 3120 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3124 : Span degreeCountOK 3124 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3128 : Span degreeCountOK 3128 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3132 : Span degreeCountOK 3132 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval3104x8 : Span degreeCountOK 3104 8 :=
  span_append (start := 3104) (lenA := 4) (lenB := 4) degreeCheck3104 degreeCheck3108
private theorem degreeInterval3112x8 : Span degreeCountOK 3112 8 :=
  span_append (start := 3112) (lenA := 4) (lenB := 4) degreeCheck3112 degreeCheck3116
private theorem degreeInterval3120x8 : Span degreeCountOK 3120 8 :=
  span_append (start := 3120) (lenA := 4) (lenB := 4) degreeCheck3120 degreeCheck3124
private theorem degreeInterval3128x8 : Span degreeCountOK 3128 8 :=
  span_append (start := 3128) (lenA := 4) (lenB := 4) degreeCheck3128 degreeCheck3132
private theorem degreeInterval3104x16 : Span degreeCountOK 3104 16 :=
  span_append (start := 3104) (lenA := 8) (lenB := 8) degreeInterval3104x8 degreeInterval3112x8
private theorem degreeInterval3120x16 : Span degreeCountOK 3120 16 :=
  span_append (start := 3120) (lenA := 8) (lenB := 8) degreeInterval3120x8 degreeInterval3128x8
private theorem degreeInterval3104x32 : Span degreeCountOK 3104 32 :=
  span_append (start := 3104) (lenA := 16) (lenB := 16) degreeInterval3104x16 degreeInterval3120x16
theorem degreeBlock3104 : Span degreeCountOK 3104 32 := degreeInterval3104x32
end BinaryDeletion.Frozen.BD01
