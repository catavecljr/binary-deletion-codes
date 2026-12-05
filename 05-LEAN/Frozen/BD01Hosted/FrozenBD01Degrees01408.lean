import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck1408 : Span degreeCountOK 1408 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1412 : Span degreeCountOK 1412 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1416 : Span degreeCountOK 1416 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1420 : Span degreeCountOK 1420 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1424 : Span degreeCountOK 1424 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1428 : Span degreeCountOK 1428 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1432 : Span degreeCountOK 1432 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1436 : Span degreeCountOK 1436 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval1408x8 : Span degreeCountOK 1408 8 :=
  span_append (start := 1408) (lenA := 4) (lenB := 4) degreeCheck1408 degreeCheck1412
private theorem degreeInterval1416x8 : Span degreeCountOK 1416 8 :=
  span_append (start := 1416) (lenA := 4) (lenB := 4) degreeCheck1416 degreeCheck1420
private theorem degreeInterval1424x8 : Span degreeCountOK 1424 8 :=
  span_append (start := 1424) (lenA := 4) (lenB := 4) degreeCheck1424 degreeCheck1428
private theorem degreeInterval1432x8 : Span degreeCountOK 1432 8 :=
  span_append (start := 1432) (lenA := 4) (lenB := 4) degreeCheck1432 degreeCheck1436
private theorem degreeInterval1408x16 : Span degreeCountOK 1408 16 :=
  span_append (start := 1408) (lenA := 8) (lenB := 8) degreeInterval1408x8 degreeInterval1416x8
private theorem degreeInterval1424x16 : Span degreeCountOK 1424 16 :=
  span_append (start := 1424) (lenA := 8) (lenB := 8) degreeInterval1424x8 degreeInterval1432x8
private theorem degreeInterval1408x32 : Span degreeCountOK 1408 32 :=
  span_append (start := 1408) (lenA := 16) (lenB := 16) degreeInterval1408x16 degreeInterval1424x16
theorem degreeBlock1408 : Span degreeCountOK 1408 32 := degreeInterval1408x32
end BinaryDeletion.Frozen.BD01
