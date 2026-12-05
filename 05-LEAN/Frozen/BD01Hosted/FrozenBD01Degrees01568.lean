import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck1568 : Span degreeCountOK 1568 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1572 : Span degreeCountOK 1572 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1576 : Span degreeCountOK 1576 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1580 : Span degreeCountOK 1580 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1584 : Span degreeCountOK 1584 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1588 : Span degreeCountOK 1588 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1592 : Span degreeCountOK 1592 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1596 : Span degreeCountOK 1596 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval1568x8 : Span degreeCountOK 1568 8 :=
  span_append (start := 1568) (lenA := 4) (lenB := 4) degreeCheck1568 degreeCheck1572
private theorem degreeInterval1576x8 : Span degreeCountOK 1576 8 :=
  span_append (start := 1576) (lenA := 4) (lenB := 4) degreeCheck1576 degreeCheck1580
private theorem degreeInterval1584x8 : Span degreeCountOK 1584 8 :=
  span_append (start := 1584) (lenA := 4) (lenB := 4) degreeCheck1584 degreeCheck1588
private theorem degreeInterval1592x8 : Span degreeCountOK 1592 8 :=
  span_append (start := 1592) (lenA := 4) (lenB := 4) degreeCheck1592 degreeCheck1596
private theorem degreeInterval1568x16 : Span degreeCountOK 1568 16 :=
  span_append (start := 1568) (lenA := 8) (lenB := 8) degreeInterval1568x8 degreeInterval1576x8
private theorem degreeInterval1584x16 : Span degreeCountOK 1584 16 :=
  span_append (start := 1584) (lenA := 8) (lenB := 8) degreeInterval1584x8 degreeInterval1592x8
private theorem degreeInterval1568x32 : Span degreeCountOK 1568 32 :=
  span_append (start := 1568) (lenA := 16) (lenB := 16) degreeInterval1568x16 degreeInterval1584x16
theorem degreeBlock1568 : Span degreeCountOK 1568 32 := degreeInterval1568x32
end BinaryDeletion.Frozen.BD01
