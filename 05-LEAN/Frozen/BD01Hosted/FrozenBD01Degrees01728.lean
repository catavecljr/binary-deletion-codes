import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck1728 : Span degreeCountOK 1728 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1732 : Span degreeCountOK 1732 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1736 : Span degreeCountOK 1736 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1740 : Span degreeCountOK 1740 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1744 : Span degreeCountOK 1744 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1748 : Span degreeCountOK 1748 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1752 : Span degreeCountOK 1752 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1756 : Span degreeCountOK 1756 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval1728x8 : Span degreeCountOK 1728 8 :=
  span_append (start := 1728) (lenA := 4) (lenB := 4) degreeCheck1728 degreeCheck1732
private theorem degreeInterval1736x8 : Span degreeCountOK 1736 8 :=
  span_append (start := 1736) (lenA := 4) (lenB := 4) degreeCheck1736 degreeCheck1740
private theorem degreeInterval1744x8 : Span degreeCountOK 1744 8 :=
  span_append (start := 1744) (lenA := 4) (lenB := 4) degreeCheck1744 degreeCheck1748
private theorem degreeInterval1752x8 : Span degreeCountOK 1752 8 :=
  span_append (start := 1752) (lenA := 4) (lenB := 4) degreeCheck1752 degreeCheck1756
private theorem degreeInterval1728x16 : Span degreeCountOK 1728 16 :=
  span_append (start := 1728) (lenA := 8) (lenB := 8) degreeInterval1728x8 degreeInterval1736x8
private theorem degreeInterval1744x16 : Span degreeCountOK 1744 16 :=
  span_append (start := 1744) (lenA := 8) (lenB := 8) degreeInterval1744x8 degreeInterval1752x8
private theorem degreeInterval1728x32 : Span degreeCountOK 1728 32 :=
  span_append (start := 1728) (lenA := 16) (lenB := 16) degreeInterval1728x16 degreeInterval1744x16
theorem degreeBlock1728 : Span degreeCountOK 1728 32 := degreeInterval1728x32
end BinaryDeletion.Frozen.BD01
