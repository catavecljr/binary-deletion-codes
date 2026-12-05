import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck1600 : Span degreeCountOK 1600 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1604 : Span degreeCountOK 1604 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1608 : Span degreeCountOK 1608 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1612 : Span degreeCountOK 1612 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1616 : Span degreeCountOK 1616 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1620 : Span degreeCountOK 1620 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1624 : Span degreeCountOK 1624 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1628 : Span degreeCountOK 1628 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval1600x8 : Span degreeCountOK 1600 8 :=
  span_append (start := 1600) (lenA := 4) (lenB := 4) degreeCheck1600 degreeCheck1604
private theorem degreeInterval1608x8 : Span degreeCountOK 1608 8 :=
  span_append (start := 1608) (lenA := 4) (lenB := 4) degreeCheck1608 degreeCheck1612
private theorem degreeInterval1616x8 : Span degreeCountOK 1616 8 :=
  span_append (start := 1616) (lenA := 4) (lenB := 4) degreeCheck1616 degreeCheck1620
private theorem degreeInterval1624x8 : Span degreeCountOK 1624 8 :=
  span_append (start := 1624) (lenA := 4) (lenB := 4) degreeCheck1624 degreeCheck1628
private theorem degreeInterval1600x16 : Span degreeCountOK 1600 16 :=
  span_append (start := 1600) (lenA := 8) (lenB := 8) degreeInterval1600x8 degreeInterval1608x8
private theorem degreeInterval1616x16 : Span degreeCountOK 1616 16 :=
  span_append (start := 1616) (lenA := 8) (lenB := 8) degreeInterval1616x8 degreeInterval1624x8
private theorem degreeInterval1600x32 : Span degreeCountOK 1600 32 :=
  span_append (start := 1600) (lenA := 16) (lenB := 16) degreeInterval1600x16 degreeInterval1616x16
theorem degreeBlock1600 : Span degreeCountOK 1600 32 := degreeInterval1600x32
end BinaryDeletion.Frozen.BD01
