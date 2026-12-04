import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck1344 : Span degreeCountOK 1344 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1348 : Span degreeCountOK 1348 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1352 : Span degreeCountOK 1352 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1356 : Span degreeCountOK 1356 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1360 : Span degreeCountOK 1360 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1364 : Span degreeCountOK 1364 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1368 : Span degreeCountOK 1368 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1372 : Span degreeCountOK 1372 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval1344x8 : Span degreeCountOK 1344 8 :=
  span_append (start := 1344) (lenA := 4) (lenB := 4) degreeCheck1344 degreeCheck1348
private theorem degreeInterval1352x8 : Span degreeCountOK 1352 8 :=
  span_append (start := 1352) (lenA := 4) (lenB := 4) degreeCheck1352 degreeCheck1356
private theorem degreeInterval1360x8 : Span degreeCountOK 1360 8 :=
  span_append (start := 1360) (lenA := 4) (lenB := 4) degreeCheck1360 degreeCheck1364
private theorem degreeInterval1368x8 : Span degreeCountOK 1368 8 :=
  span_append (start := 1368) (lenA := 4) (lenB := 4) degreeCheck1368 degreeCheck1372
private theorem degreeInterval1344x16 : Span degreeCountOK 1344 16 :=
  span_append (start := 1344) (lenA := 8) (lenB := 8) degreeInterval1344x8 degreeInterval1352x8
private theorem degreeInterval1360x16 : Span degreeCountOK 1360 16 :=
  span_append (start := 1360) (lenA := 8) (lenB := 8) degreeInterval1360x8 degreeInterval1368x8
private theorem degreeInterval1344x32 : Span degreeCountOK 1344 32 :=
  span_append (start := 1344) (lenA := 16) (lenB := 16) degreeInterval1344x16 degreeInterval1360x16
theorem degreeBlock1344 : Span degreeCountOK 1344 32 := degreeInterval1344x32
end BinaryDeletion.Frozen.BD01
