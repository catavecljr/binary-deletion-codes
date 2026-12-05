import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck1632 : Span degreeCountOK 1632 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1636 : Span degreeCountOK 1636 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1640 : Span degreeCountOK 1640 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1644 : Span degreeCountOK 1644 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1648 : Span degreeCountOK 1648 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1652 : Span degreeCountOK 1652 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1656 : Span degreeCountOK 1656 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1660 : Span degreeCountOK 1660 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval1632x8 : Span degreeCountOK 1632 8 :=
  span_append (start := 1632) (lenA := 4) (lenB := 4) degreeCheck1632 degreeCheck1636
private theorem degreeInterval1640x8 : Span degreeCountOK 1640 8 :=
  span_append (start := 1640) (lenA := 4) (lenB := 4) degreeCheck1640 degreeCheck1644
private theorem degreeInterval1648x8 : Span degreeCountOK 1648 8 :=
  span_append (start := 1648) (lenA := 4) (lenB := 4) degreeCheck1648 degreeCheck1652
private theorem degreeInterval1656x8 : Span degreeCountOK 1656 8 :=
  span_append (start := 1656) (lenA := 4) (lenB := 4) degreeCheck1656 degreeCheck1660
private theorem degreeInterval1632x16 : Span degreeCountOK 1632 16 :=
  span_append (start := 1632) (lenA := 8) (lenB := 8) degreeInterval1632x8 degreeInterval1640x8
private theorem degreeInterval1648x16 : Span degreeCountOK 1648 16 :=
  span_append (start := 1648) (lenA := 8) (lenB := 8) degreeInterval1648x8 degreeInterval1656x8
private theorem degreeInterval1632x32 : Span degreeCountOK 1632 32 :=
  span_append (start := 1632) (lenA := 16) (lenB := 16) degreeInterval1632x16 degreeInterval1648x16
theorem degreeBlock1632 : Span degreeCountOK 1632 32 := degreeInterval1632x32
end BinaryDeletion.Frozen.BD01
