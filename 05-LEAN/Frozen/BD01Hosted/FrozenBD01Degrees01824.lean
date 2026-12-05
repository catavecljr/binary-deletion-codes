import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck1824 : Span degreeCountOK 1824 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1828 : Span degreeCountOK 1828 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1832 : Span degreeCountOK 1832 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1836 : Span degreeCountOK 1836 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1840 : Span degreeCountOK 1840 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1844 : Span degreeCountOK 1844 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1848 : Span degreeCountOK 1848 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1852 : Span degreeCountOK 1852 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval1824x8 : Span degreeCountOK 1824 8 :=
  span_append (start := 1824) (lenA := 4) (lenB := 4) degreeCheck1824 degreeCheck1828
private theorem degreeInterval1832x8 : Span degreeCountOK 1832 8 :=
  span_append (start := 1832) (lenA := 4) (lenB := 4) degreeCheck1832 degreeCheck1836
private theorem degreeInterval1840x8 : Span degreeCountOK 1840 8 :=
  span_append (start := 1840) (lenA := 4) (lenB := 4) degreeCheck1840 degreeCheck1844
private theorem degreeInterval1848x8 : Span degreeCountOK 1848 8 :=
  span_append (start := 1848) (lenA := 4) (lenB := 4) degreeCheck1848 degreeCheck1852
private theorem degreeInterval1824x16 : Span degreeCountOK 1824 16 :=
  span_append (start := 1824) (lenA := 8) (lenB := 8) degreeInterval1824x8 degreeInterval1832x8
private theorem degreeInterval1840x16 : Span degreeCountOK 1840 16 :=
  span_append (start := 1840) (lenA := 8) (lenB := 8) degreeInterval1840x8 degreeInterval1848x8
private theorem degreeInterval1824x32 : Span degreeCountOK 1824 32 :=
  span_append (start := 1824) (lenA := 16) (lenB := 16) degreeInterval1824x16 degreeInterval1840x16
theorem degreeBlock1824 : Span degreeCountOK 1824 32 := degreeInterval1824x32
end BinaryDeletion.Frozen.BD01
