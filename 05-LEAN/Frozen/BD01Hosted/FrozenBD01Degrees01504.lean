import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck1504 : Span degreeCountOK 1504 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1508 : Span degreeCountOK 1508 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1512 : Span degreeCountOK 1512 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1516 : Span degreeCountOK 1516 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1520 : Span degreeCountOK 1520 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1524 : Span degreeCountOK 1524 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1528 : Span degreeCountOK 1528 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1532 : Span degreeCountOK 1532 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval1504x8 : Span degreeCountOK 1504 8 :=
  span_append (start := 1504) (lenA := 4) (lenB := 4) degreeCheck1504 degreeCheck1508
private theorem degreeInterval1512x8 : Span degreeCountOK 1512 8 :=
  span_append (start := 1512) (lenA := 4) (lenB := 4) degreeCheck1512 degreeCheck1516
private theorem degreeInterval1520x8 : Span degreeCountOK 1520 8 :=
  span_append (start := 1520) (lenA := 4) (lenB := 4) degreeCheck1520 degreeCheck1524
private theorem degreeInterval1528x8 : Span degreeCountOK 1528 8 :=
  span_append (start := 1528) (lenA := 4) (lenB := 4) degreeCheck1528 degreeCheck1532
private theorem degreeInterval1504x16 : Span degreeCountOK 1504 16 :=
  span_append (start := 1504) (lenA := 8) (lenB := 8) degreeInterval1504x8 degreeInterval1512x8
private theorem degreeInterval1520x16 : Span degreeCountOK 1520 16 :=
  span_append (start := 1520) (lenA := 8) (lenB := 8) degreeInterval1520x8 degreeInterval1528x8
private theorem degreeInterval1504x32 : Span degreeCountOK 1504 32 :=
  span_append (start := 1504) (lenA := 16) (lenB := 16) degreeInterval1504x16 degreeInterval1520x16
theorem degreeBlock1504 : Span degreeCountOK 1504 32 := degreeInterval1504x32
end BinaryDeletion.Frozen.BD01
