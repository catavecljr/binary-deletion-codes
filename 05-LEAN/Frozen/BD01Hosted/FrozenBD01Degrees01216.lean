import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck1216 : Span degreeCountOK 1216 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1220 : Span degreeCountOK 1220 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1224 : Span degreeCountOK 1224 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1228 : Span degreeCountOK 1228 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1232 : Span degreeCountOK 1232 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1236 : Span degreeCountOK 1236 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1240 : Span degreeCountOK 1240 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1244 : Span degreeCountOK 1244 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval1216x8 : Span degreeCountOK 1216 8 :=
  span_append (start := 1216) (lenA := 4) (lenB := 4) degreeCheck1216 degreeCheck1220
private theorem degreeInterval1224x8 : Span degreeCountOK 1224 8 :=
  span_append (start := 1224) (lenA := 4) (lenB := 4) degreeCheck1224 degreeCheck1228
private theorem degreeInterval1232x8 : Span degreeCountOK 1232 8 :=
  span_append (start := 1232) (lenA := 4) (lenB := 4) degreeCheck1232 degreeCheck1236
private theorem degreeInterval1240x8 : Span degreeCountOK 1240 8 :=
  span_append (start := 1240) (lenA := 4) (lenB := 4) degreeCheck1240 degreeCheck1244
private theorem degreeInterval1216x16 : Span degreeCountOK 1216 16 :=
  span_append (start := 1216) (lenA := 8) (lenB := 8) degreeInterval1216x8 degreeInterval1224x8
private theorem degreeInterval1232x16 : Span degreeCountOK 1232 16 :=
  span_append (start := 1232) (lenA := 8) (lenB := 8) degreeInterval1232x8 degreeInterval1240x8
private theorem degreeInterval1216x32 : Span degreeCountOK 1216 32 :=
  span_append (start := 1216) (lenA := 16) (lenB := 16) degreeInterval1216x16 degreeInterval1232x16
theorem degreeBlock1216 : Span degreeCountOK 1216 32 := degreeInterval1216x32
end BinaryDeletion.Frozen.BD01
