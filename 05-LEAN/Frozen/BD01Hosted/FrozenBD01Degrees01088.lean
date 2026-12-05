import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck1088 : Span degreeCountOK 1088 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1092 : Span degreeCountOK 1092 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1096 : Span degreeCountOK 1096 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1100 : Span degreeCountOK 1100 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1104 : Span degreeCountOK 1104 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1108 : Span degreeCountOK 1108 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1112 : Span degreeCountOK 1112 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1116 : Span degreeCountOK 1116 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval1088x8 : Span degreeCountOK 1088 8 :=
  span_append (start := 1088) (lenA := 4) (lenB := 4) degreeCheck1088 degreeCheck1092
private theorem degreeInterval1096x8 : Span degreeCountOK 1096 8 :=
  span_append (start := 1096) (lenA := 4) (lenB := 4) degreeCheck1096 degreeCheck1100
private theorem degreeInterval1104x8 : Span degreeCountOK 1104 8 :=
  span_append (start := 1104) (lenA := 4) (lenB := 4) degreeCheck1104 degreeCheck1108
private theorem degreeInterval1112x8 : Span degreeCountOK 1112 8 :=
  span_append (start := 1112) (lenA := 4) (lenB := 4) degreeCheck1112 degreeCheck1116
private theorem degreeInterval1088x16 : Span degreeCountOK 1088 16 :=
  span_append (start := 1088) (lenA := 8) (lenB := 8) degreeInterval1088x8 degreeInterval1096x8
private theorem degreeInterval1104x16 : Span degreeCountOK 1104 16 :=
  span_append (start := 1104) (lenA := 8) (lenB := 8) degreeInterval1104x8 degreeInterval1112x8
private theorem degreeInterval1088x32 : Span degreeCountOK 1088 32 :=
  span_append (start := 1088) (lenA := 16) (lenB := 16) degreeInterval1088x16 degreeInterval1104x16
theorem degreeBlock1088 : Span degreeCountOK 1088 32 := degreeInterval1088x32
end BinaryDeletion.Frozen.BD01
