import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck1792 : Span degreeCountOK 1792 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1796 : Span degreeCountOK 1796 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1800 : Span degreeCountOK 1800 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1804 : Span degreeCountOK 1804 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1808 : Span degreeCountOK 1808 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1812 : Span degreeCountOK 1812 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1816 : Span degreeCountOK 1816 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1820 : Span degreeCountOK 1820 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval1792x8 : Span degreeCountOK 1792 8 :=
  span_append (start := 1792) (lenA := 4) (lenB := 4) degreeCheck1792 degreeCheck1796
private theorem degreeInterval1800x8 : Span degreeCountOK 1800 8 :=
  span_append (start := 1800) (lenA := 4) (lenB := 4) degreeCheck1800 degreeCheck1804
private theorem degreeInterval1808x8 : Span degreeCountOK 1808 8 :=
  span_append (start := 1808) (lenA := 4) (lenB := 4) degreeCheck1808 degreeCheck1812
private theorem degreeInterval1816x8 : Span degreeCountOK 1816 8 :=
  span_append (start := 1816) (lenA := 4) (lenB := 4) degreeCheck1816 degreeCheck1820
private theorem degreeInterval1792x16 : Span degreeCountOK 1792 16 :=
  span_append (start := 1792) (lenA := 8) (lenB := 8) degreeInterval1792x8 degreeInterval1800x8
private theorem degreeInterval1808x16 : Span degreeCountOK 1808 16 :=
  span_append (start := 1808) (lenA := 8) (lenB := 8) degreeInterval1808x8 degreeInterval1816x8
private theorem degreeInterval1792x32 : Span degreeCountOK 1792 32 :=
  span_append (start := 1792) (lenA := 16) (lenB := 16) degreeInterval1792x16 degreeInterval1808x16
theorem degreeBlock1792 : Span degreeCountOK 1792 32 := degreeInterval1792x32
end BinaryDeletion.Frozen.BD01
