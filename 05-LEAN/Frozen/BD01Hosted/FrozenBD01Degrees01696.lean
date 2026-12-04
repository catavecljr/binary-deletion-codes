import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck1696 : Span degreeCountOK 1696 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1700 : Span degreeCountOK 1700 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1704 : Span degreeCountOK 1704 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1708 : Span degreeCountOK 1708 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1712 : Span degreeCountOK 1712 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1716 : Span degreeCountOK 1716 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1720 : Span degreeCountOK 1720 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1724 : Span degreeCountOK 1724 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval1696x8 : Span degreeCountOK 1696 8 :=
  span_append (start := 1696) (lenA := 4) (lenB := 4) degreeCheck1696 degreeCheck1700
private theorem degreeInterval1704x8 : Span degreeCountOK 1704 8 :=
  span_append (start := 1704) (lenA := 4) (lenB := 4) degreeCheck1704 degreeCheck1708
private theorem degreeInterval1712x8 : Span degreeCountOK 1712 8 :=
  span_append (start := 1712) (lenA := 4) (lenB := 4) degreeCheck1712 degreeCheck1716
private theorem degreeInterval1720x8 : Span degreeCountOK 1720 8 :=
  span_append (start := 1720) (lenA := 4) (lenB := 4) degreeCheck1720 degreeCheck1724
private theorem degreeInterval1696x16 : Span degreeCountOK 1696 16 :=
  span_append (start := 1696) (lenA := 8) (lenB := 8) degreeInterval1696x8 degreeInterval1704x8
private theorem degreeInterval1712x16 : Span degreeCountOK 1712 16 :=
  span_append (start := 1712) (lenA := 8) (lenB := 8) degreeInterval1712x8 degreeInterval1720x8
private theorem degreeInterval1696x32 : Span degreeCountOK 1696 32 :=
  span_append (start := 1696) (lenA := 16) (lenB := 16) degreeInterval1696x16 degreeInterval1712x16
theorem degreeBlock1696 : Span degreeCountOK 1696 32 := degreeInterval1696x32
end BinaryDeletion.Frozen.BD01
