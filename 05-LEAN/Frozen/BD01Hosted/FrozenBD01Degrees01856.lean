import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck1856 : Span degreeCountOK 1856 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1860 : Span degreeCountOK 1860 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1864 : Span degreeCountOK 1864 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1868 : Span degreeCountOK 1868 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1872 : Span degreeCountOK 1872 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1876 : Span degreeCountOK 1876 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1880 : Span degreeCountOK 1880 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1884 : Span degreeCountOK 1884 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval1856x8 : Span degreeCountOK 1856 8 :=
  span_append (start := 1856) (lenA := 4) (lenB := 4) degreeCheck1856 degreeCheck1860
private theorem degreeInterval1864x8 : Span degreeCountOK 1864 8 :=
  span_append (start := 1864) (lenA := 4) (lenB := 4) degreeCheck1864 degreeCheck1868
private theorem degreeInterval1872x8 : Span degreeCountOK 1872 8 :=
  span_append (start := 1872) (lenA := 4) (lenB := 4) degreeCheck1872 degreeCheck1876
private theorem degreeInterval1880x8 : Span degreeCountOK 1880 8 :=
  span_append (start := 1880) (lenA := 4) (lenB := 4) degreeCheck1880 degreeCheck1884
private theorem degreeInterval1856x16 : Span degreeCountOK 1856 16 :=
  span_append (start := 1856) (lenA := 8) (lenB := 8) degreeInterval1856x8 degreeInterval1864x8
private theorem degreeInterval1872x16 : Span degreeCountOK 1872 16 :=
  span_append (start := 1872) (lenA := 8) (lenB := 8) degreeInterval1872x8 degreeInterval1880x8
private theorem degreeInterval1856x32 : Span degreeCountOK 1856 32 :=
  span_append (start := 1856) (lenA := 16) (lenB := 16) degreeInterval1856x16 degreeInterval1872x16
theorem degreeBlock1856 : Span degreeCountOK 1856 32 := degreeInterval1856x32
end BinaryDeletion.Frozen.BD01
