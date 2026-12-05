import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck1280 : Span degreeCountOK 1280 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1284 : Span degreeCountOK 1284 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1288 : Span degreeCountOK 1288 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1292 : Span degreeCountOK 1292 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1296 : Span degreeCountOK 1296 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1300 : Span degreeCountOK 1300 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1304 : Span degreeCountOK 1304 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1308 : Span degreeCountOK 1308 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval1280x8 : Span degreeCountOK 1280 8 :=
  span_append (start := 1280) (lenA := 4) (lenB := 4) degreeCheck1280 degreeCheck1284
private theorem degreeInterval1288x8 : Span degreeCountOK 1288 8 :=
  span_append (start := 1288) (lenA := 4) (lenB := 4) degreeCheck1288 degreeCheck1292
private theorem degreeInterval1296x8 : Span degreeCountOK 1296 8 :=
  span_append (start := 1296) (lenA := 4) (lenB := 4) degreeCheck1296 degreeCheck1300
private theorem degreeInterval1304x8 : Span degreeCountOK 1304 8 :=
  span_append (start := 1304) (lenA := 4) (lenB := 4) degreeCheck1304 degreeCheck1308
private theorem degreeInterval1280x16 : Span degreeCountOK 1280 16 :=
  span_append (start := 1280) (lenA := 8) (lenB := 8) degreeInterval1280x8 degreeInterval1288x8
private theorem degreeInterval1296x16 : Span degreeCountOK 1296 16 :=
  span_append (start := 1296) (lenA := 8) (lenB := 8) degreeInterval1296x8 degreeInterval1304x8
private theorem degreeInterval1280x32 : Span degreeCountOK 1280 32 :=
  span_append (start := 1280) (lenA := 16) (lenB := 16) degreeInterval1280x16 degreeInterval1296x16
theorem degreeBlock1280 : Span degreeCountOK 1280 32 := degreeInterval1280x32
end BinaryDeletion.Frozen.BD01
