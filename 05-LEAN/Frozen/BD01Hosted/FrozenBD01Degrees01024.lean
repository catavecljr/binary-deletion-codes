import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck1024 : Span degreeCountOK 1024 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1028 : Span degreeCountOK 1028 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1032 : Span degreeCountOK 1032 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1036 : Span degreeCountOK 1036 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1040 : Span degreeCountOK 1040 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1044 : Span degreeCountOK 1044 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1048 : Span degreeCountOK 1048 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1052 : Span degreeCountOK 1052 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval1024x8 : Span degreeCountOK 1024 8 :=
  span_append (start := 1024) (lenA := 4) (lenB := 4) degreeCheck1024 degreeCheck1028
private theorem degreeInterval1032x8 : Span degreeCountOK 1032 8 :=
  span_append (start := 1032) (lenA := 4) (lenB := 4) degreeCheck1032 degreeCheck1036
private theorem degreeInterval1040x8 : Span degreeCountOK 1040 8 :=
  span_append (start := 1040) (lenA := 4) (lenB := 4) degreeCheck1040 degreeCheck1044
private theorem degreeInterval1048x8 : Span degreeCountOK 1048 8 :=
  span_append (start := 1048) (lenA := 4) (lenB := 4) degreeCheck1048 degreeCheck1052
private theorem degreeInterval1024x16 : Span degreeCountOK 1024 16 :=
  span_append (start := 1024) (lenA := 8) (lenB := 8) degreeInterval1024x8 degreeInterval1032x8
private theorem degreeInterval1040x16 : Span degreeCountOK 1040 16 :=
  span_append (start := 1040) (lenA := 8) (lenB := 8) degreeInterval1040x8 degreeInterval1048x8
private theorem degreeInterval1024x32 : Span degreeCountOK 1024 32 :=
  span_append (start := 1024) (lenA := 16) (lenB := 16) degreeInterval1024x16 degreeInterval1040x16
theorem degreeBlock1024 : Span degreeCountOK 1024 32 := degreeInterval1024x32
end BinaryDeletion.Frozen.BD01
