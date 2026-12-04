import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck1152 : Span degreeCountOK 1152 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1156 : Span degreeCountOK 1156 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1160 : Span degreeCountOK 1160 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1164 : Span degreeCountOK 1164 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1168 : Span degreeCountOK 1168 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1172 : Span degreeCountOK 1172 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1176 : Span degreeCountOK 1176 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1180 : Span degreeCountOK 1180 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval1152x8 : Span degreeCountOK 1152 8 :=
  span_append (start := 1152) (lenA := 4) (lenB := 4) degreeCheck1152 degreeCheck1156
private theorem degreeInterval1160x8 : Span degreeCountOK 1160 8 :=
  span_append (start := 1160) (lenA := 4) (lenB := 4) degreeCheck1160 degreeCheck1164
private theorem degreeInterval1168x8 : Span degreeCountOK 1168 8 :=
  span_append (start := 1168) (lenA := 4) (lenB := 4) degreeCheck1168 degreeCheck1172
private theorem degreeInterval1176x8 : Span degreeCountOK 1176 8 :=
  span_append (start := 1176) (lenA := 4) (lenB := 4) degreeCheck1176 degreeCheck1180
private theorem degreeInterval1152x16 : Span degreeCountOK 1152 16 :=
  span_append (start := 1152) (lenA := 8) (lenB := 8) degreeInterval1152x8 degreeInterval1160x8
private theorem degreeInterval1168x16 : Span degreeCountOK 1168 16 :=
  span_append (start := 1168) (lenA := 8) (lenB := 8) degreeInterval1168x8 degreeInterval1176x8
private theorem degreeInterval1152x32 : Span degreeCountOK 1152 32 :=
  span_append (start := 1152) (lenA := 16) (lenB := 16) degreeInterval1152x16 degreeInterval1168x16
theorem degreeBlock1152 : Span degreeCountOK 1152 32 := degreeInterval1152x32
end BinaryDeletion.Frozen.BD01
