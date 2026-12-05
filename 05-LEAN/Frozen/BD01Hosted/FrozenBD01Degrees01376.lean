import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck1376 : Span degreeCountOK 1376 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1380 : Span degreeCountOK 1380 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1384 : Span degreeCountOK 1384 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1388 : Span degreeCountOK 1388 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1392 : Span degreeCountOK 1392 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1396 : Span degreeCountOK 1396 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1400 : Span degreeCountOK 1400 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1404 : Span degreeCountOK 1404 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval1376x8 : Span degreeCountOK 1376 8 :=
  span_append (start := 1376) (lenA := 4) (lenB := 4) degreeCheck1376 degreeCheck1380
private theorem degreeInterval1384x8 : Span degreeCountOK 1384 8 :=
  span_append (start := 1384) (lenA := 4) (lenB := 4) degreeCheck1384 degreeCheck1388
private theorem degreeInterval1392x8 : Span degreeCountOK 1392 8 :=
  span_append (start := 1392) (lenA := 4) (lenB := 4) degreeCheck1392 degreeCheck1396
private theorem degreeInterval1400x8 : Span degreeCountOK 1400 8 :=
  span_append (start := 1400) (lenA := 4) (lenB := 4) degreeCheck1400 degreeCheck1404
private theorem degreeInterval1376x16 : Span degreeCountOK 1376 16 :=
  span_append (start := 1376) (lenA := 8) (lenB := 8) degreeInterval1376x8 degreeInterval1384x8
private theorem degreeInterval1392x16 : Span degreeCountOK 1392 16 :=
  span_append (start := 1392) (lenA := 8) (lenB := 8) degreeInterval1392x8 degreeInterval1400x8
private theorem degreeInterval1376x32 : Span degreeCountOK 1376 32 :=
  span_append (start := 1376) (lenA := 16) (lenB := 16) degreeInterval1376x16 degreeInterval1392x16
theorem degreeBlock1376 : Span degreeCountOK 1376 32 := degreeInterval1376x32
end BinaryDeletion.Frozen.BD01
