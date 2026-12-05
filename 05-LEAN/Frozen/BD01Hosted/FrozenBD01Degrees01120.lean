import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck1120 : Span degreeCountOK 1120 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1124 : Span degreeCountOK 1124 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1128 : Span degreeCountOK 1128 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1132 : Span degreeCountOK 1132 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1136 : Span degreeCountOK 1136 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1140 : Span degreeCountOK 1140 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1144 : Span degreeCountOK 1144 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1148 : Span degreeCountOK 1148 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval1120x8 : Span degreeCountOK 1120 8 :=
  span_append (start := 1120) (lenA := 4) (lenB := 4) degreeCheck1120 degreeCheck1124
private theorem degreeInterval1128x8 : Span degreeCountOK 1128 8 :=
  span_append (start := 1128) (lenA := 4) (lenB := 4) degreeCheck1128 degreeCheck1132
private theorem degreeInterval1136x8 : Span degreeCountOK 1136 8 :=
  span_append (start := 1136) (lenA := 4) (lenB := 4) degreeCheck1136 degreeCheck1140
private theorem degreeInterval1144x8 : Span degreeCountOK 1144 8 :=
  span_append (start := 1144) (lenA := 4) (lenB := 4) degreeCheck1144 degreeCheck1148
private theorem degreeInterval1120x16 : Span degreeCountOK 1120 16 :=
  span_append (start := 1120) (lenA := 8) (lenB := 8) degreeInterval1120x8 degreeInterval1128x8
private theorem degreeInterval1136x16 : Span degreeCountOK 1136 16 :=
  span_append (start := 1136) (lenA := 8) (lenB := 8) degreeInterval1136x8 degreeInterval1144x8
private theorem degreeInterval1120x32 : Span degreeCountOK 1120 32 :=
  span_append (start := 1120) (lenA := 16) (lenB := 16) degreeInterval1120x16 degreeInterval1136x16
theorem degreeBlock1120 : Span degreeCountOK 1120 32 := degreeInterval1120x32
end BinaryDeletion.Frozen.BD01
