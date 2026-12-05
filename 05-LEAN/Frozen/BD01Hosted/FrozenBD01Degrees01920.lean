import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck1920 : Span degreeCountOK 1920 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1924 : Span degreeCountOK 1924 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1928 : Span degreeCountOK 1928 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1932 : Span degreeCountOK 1932 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1936 : Span degreeCountOK 1936 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1940 : Span degreeCountOK 1940 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1944 : Span degreeCountOK 1944 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1948 : Span degreeCountOK 1948 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval1920x8 : Span degreeCountOK 1920 8 :=
  span_append (start := 1920) (lenA := 4) (lenB := 4) degreeCheck1920 degreeCheck1924
private theorem degreeInterval1928x8 : Span degreeCountOK 1928 8 :=
  span_append (start := 1928) (lenA := 4) (lenB := 4) degreeCheck1928 degreeCheck1932
private theorem degreeInterval1936x8 : Span degreeCountOK 1936 8 :=
  span_append (start := 1936) (lenA := 4) (lenB := 4) degreeCheck1936 degreeCheck1940
private theorem degreeInterval1944x8 : Span degreeCountOK 1944 8 :=
  span_append (start := 1944) (lenA := 4) (lenB := 4) degreeCheck1944 degreeCheck1948
private theorem degreeInterval1920x16 : Span degreeCountOK 1920 16 :=
  span_append (start := 1920) (lenA := 8) (lenB := 8) degreeInterval1920x8 degreeInterval1928x8
private theorem degreeInterval1936x16 : Span degreeCountOK 1936 16 :=
  span_append (start := 1936) (lenA := 8) (lenB := 8) degreeInterval1936x8 degreeInterval1944x8
private theorem degreeInterval1920x32 : Span degreeCountOK 1920 32 :=
  span_append (start := 1920) (lenA := 16) (lenB := 16) degreeInterval1920x16 degreeInterval1936x16
theorem degreeBlock1920 : Span degreeCountOK 1920 32 := degreeInterval1920x32
end BinaryDeletion.Frozen.BD01
