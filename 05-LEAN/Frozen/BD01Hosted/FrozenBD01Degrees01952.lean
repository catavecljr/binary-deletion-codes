import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck1952 : Span degreeCountOK 1952 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1956 : Span degreeCountOK 1956 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1960 : Span degreeCountOK 1960 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1964 : Span degreeCountOK 1964 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1968 : Span degreeCountOK 1968 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1972 : Span degreeCountOK 1972 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1976 : Span degreeCountOK 1976 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1980 : Span degreeCountOK 1980 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval1952x8 : Span degreeCountOK 1952 8 :=
  span_append (start := 1952) (lenA := 4) (lenB := 4) degreeCheck1952 degreeCheck1956
private theorem degreeInterval1960x8 : Span degreeCountOK 1960 8 :=
  span_append (start := 1960) (lenA := 4) (lenB := 4) degreeCheck1960 degreeCheck1964
private theorem degreeInterval1968x8 : Span degreeCountOK 1968 8 :=
  span_append (start := 1968) (lenA := 4) (lenB := 4) degreeCheck1968 degreeCheck1972
private theorem degreeInterval1976x8 : Span degreeCountOK 1976 8 :=
  span_append (start := 1976) (lenA := 4) (lenB := 4) degreeCheck1976 degreeCheck1980
private theorem degreeInterval1952x16 : Span degreeCountOK 1952 16 :=
  span_append (start := 1952) (lenA := 8) (lenB := 8) degreeInterval1952x8 degreeInterval1960x8
private theorem degreeInterval1968x16 : Span degreeCountOK 1968 16 :=
  span_append (start := 1968) (lenA := 8) (lenB := 8) degreeInterval1968x8 degreeInterval1976x8
private theorem degreeInterval1952x32 : Span degreeCountOK 1952 32 :=
  span_append (start := 1952) (lenA := 16) (lenB := 16) degreeInterval1952x16 degreeInterval1968x16
theorem degreeBlock1952 : Span degreeCountOK 1952 32 := degreeInterval1952x32
end BinaryDeletion.Frozen.BD01
