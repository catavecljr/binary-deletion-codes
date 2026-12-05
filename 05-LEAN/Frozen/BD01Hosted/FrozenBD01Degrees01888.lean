import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck1888 : Span degreeCountOK 1888 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1892 : Span degreeCountOK 1892 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1896 : Span degreeCountOK 1896 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1900 : Span degreeCountOK 1900 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1904 : Span degreeCountOK 1904 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1908 : Span degreeCountOK 1908 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1912 : Span degreeCountOK 1912 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1916 : Span degreeCountOK 1916 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval1888x8 : Span degreeCountOK 1888 8 :=
  span_append (start := 1888) (lenA := 4) (lenB := 4) degreeCheck1888 degreeCheck1892
private theorem degreeInterval1896x8 : Span degreeCountOK 1896 8 :=
  span_append (start := 1896) (lenA := 4) (lenB := 4) degreeCheck1896 degreeCheck1900
private theorem degreeInterval1904x8 : Span degreeCountOK 1904 8 :=
  span_append (start := 1904) (lenA := 4) (lenB := 4) degreeCheck1904 degreeCheck1908
private theorem degreeInterval1912x8 : Span degreeCountOK 1912 8 :=
  span_append (start := 1912) (lenA := 4) (lenB := 4) degreeCheck1912 degreeCheck1916
private theorem degreeInterval1888x16 : Span degreeCountOK 1888 16 :=
  span_append (start := 1888) (lenA := 8) (lenB := 8) degreeInterval1888x8 degreeInterval1896x8
private theorem degreeInterval1904x16 : Span degreeCountOK 1904 16 :=
  span_append (start := 1904) (lenA := 8) (lenB := 8) degreeInterval1904x8 degreeInterval1912x8
private theorem degreeInterval1888x32 : Span degreeCountOK 1888 32 :=
  span_append (start := 1888) (lenA := 16) (lenB := 16) degreeInterval1888x16 degreeInterval1904x16
theorem degreeBlock1888 : Span degreeCountOK 1888 32 := degreeInterval1888x32
end BinaryDeletion.Frozen.BD01
