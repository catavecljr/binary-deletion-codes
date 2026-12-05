import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck960 : Span degreeCountOK 960 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck964 : Span degreeCountOK 964 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck968 : Span degreeCountOK 968 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck972 : Span degreeCountOK 972 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck976 : Span degreeCountOK 976 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck980 : Span degreeCountOK 980 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck984 : Span degreeCountOK 984 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck988 : Span degreeCountOK 988 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval960x8 : Span degreeCountOK 960 8 :=
  span_append (start := 960) (lenA := 4) (lenB := 4) degreeCheck960 degreeCheck964
private theorem degreeInterval968x8 : Span degreeCountOK 968 8 :=
  span_append (start := 968) (lenA := 4) (lenB := 4) degreeCheck968 degreeCheck972
private theorem degreeInterval976x8 : Span degreeCountOK 976 8 :=
  span_append (start := 976) (lenA := 4) (lenB := 4) degreeCheck976 degreeCheck980
private theorem degreeInterval984x8 : Span degreeCountOK 984 8 :=
  span_append (start := 984) (lenA := 4) (lenB := 4) degreeCheck984 degreeCheck988
private theorem degreeInterval960x16 : Span degreeCountOK 960 16 :=
  span_append (start := 960) (lenA := 8) (lenB := 8) degreeInterval960x8 degreeInterval968x8
private theorem degreeInterval976x16 : Span degreeCountOK 976 16 :=
  span_append (start := 976) (lenA := 8) (lenB := 8) degreeInterval976x8 degreeInterval984x8
private theorem degreeInterval960x32 : Span degreeCountOK 960 32 :=
  span_append (start := 960) (lenA := 16) (lenB := 16) degreeInterval960x16 degreeInterval976x16
theorem degreeBlock960 : Span degreeCountOK 960 32 := degreeInterval960x32
end BinaryDeletion.Frozen.BD01
