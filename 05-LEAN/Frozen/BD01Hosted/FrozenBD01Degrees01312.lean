import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck1312 : Span degreeCountOK 1312 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1316 : Span degreeCountOK 1316 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1320 : Span degreeCountOK 1320 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1324 : Span degreeCountOK 1324 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1328 : Span degreeCountOK 1328 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1332 : Span degreeCountOK 1332 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1336 : Span degreeCountOK 1336 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1340 : Span degreeCountOK 1340 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval1312x8 : Span degreeCountOK 1312 8 :=
  span_append (start := 1312) (lenA := 4) (lenB := 4) degreeCheck1312 degreeCheck1316
private theorem degreeInterval1320x8 : Span degreeCountOK 1320 8 :=
  span_append (start := 1320) (lenA := 4) (lenB := 4) degreeCheck1320 degreeCheck1324
private theorem degreeInterval1328x8 : Span degreeCountOK 1328 8 :=
  span_append (start := 1328) (lenA := 4) (lenB := 4) degreeCheck1328 degreeCheck1332
private theorem degreeInterval1336x8 : Span degreeCountOK 1336 8 :=
  span_append (start := 1336) (lenA := 4) (lenB := 4) degreeCheck1336 degreeCheck1340
private theorem degreeInterval1312x16 : Span degreeCountOK 1312 16 :=
  span_append (start := 1312) (lenA := 8) (lenB := 8) degreeInterval1312x8 degreeInterval1320x8
private theorem degreeInterval1328x16 : Span degreeCountOK 1328 16 :=
  span_append (start := 1328) (lenA := 8) (lenB := 8) degreeInterval1328x8 degreeInterval1336x8
private theorem degreeInterval1312x32 : Span degreeCountOK 1312 32 :=
  span_append (start := 1312) (lenA := 16) (lenB := 16) degreeInterval1312x16 degreeInterval1328x16
theorem degreeBlock1312 : Span degreeCountOK 1312 32 := degreeInterval1312x32
end BinaryDeletion.Frozen.BD01
