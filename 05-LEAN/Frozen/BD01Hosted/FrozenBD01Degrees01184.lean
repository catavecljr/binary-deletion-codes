import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck1184 : Span degreeCountOK 1184 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1188 : Span degreeCountOK 1188 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1192 : Span degreeCountOK 1192 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1196 : Span degreeCountOK 1196 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1200 : Span degreeCountOK 1200 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1204 : Span degreeCountOK 1204 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1208 : Span degreeCountOK 1208 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1212 : Span degreeCountOK 1212 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval1184x8 : Span degreeCountOK 1184 8 :=
  span_append (start := 1184) (lenA := 4) (lenB := 4) degreeCheck1184 degreeCheck1188
private theorem degreeInterval1192x8 : Span degreeCountOK 1192 8 :=
  span_append (start := 1192) (lenA := 4) (lenB := 4) degreeCheck1192 degreeCheck1196
private theorem degreeInterval1200x8 : Span degreeCountOK 1200 8 :=
  span_append (start := 1200) (lenA := 4) (lenB := 4) degreeCheck1200 degreeCheck1204
private theorem degreeInterval1208x8 : Span degreeCountOK 1208 8 :=
  span_append (start := 1208) (lenA := 4) (lenB := 4) degreeCheck1208 degreeCheck1212
private theorem degreeInterval1184x16 : Span degreeCountOK 1184 16 :=
  span_append (start := 1184) (lenA := 8) (lenB := 8) degreeInterval1184x8 degreeInterval1192x8
private theorem degreeInterval1200x16 : Span degreeCountOK 1200 16 :=
  span_append (start := 1200) (lenA := 8) (lenB := 8) degreeInterval1200x8 degreeInterval1208x8
private theorem degreeInterval1184x32 : Span degreeCountOK 1184 32 :=
  span_append (start := 1184) (lenA := 16) (lenB := 16) degreeInterval1184x16 degreeInterval1200x16
theorem degreeBlock1184 : Span degreeCountOK 1184 32 := degreeInterval1184x32
end BinaryDeletion.Frozen.BD01
