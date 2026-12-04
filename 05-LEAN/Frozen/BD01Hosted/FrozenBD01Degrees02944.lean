import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck2944 : Span degreeCountOK 2944 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2948 : Span degreeCountOK 2948 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2952 : Span degreeCountOK 2952 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2956 : Span degreeCountOK 2956 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2960 : Span degreeCountOK 2960 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2964 : Span degreeCountOK 2964 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2968 : Span degreeCountOK 2968 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2972 : Span degreeCountOK 2972 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval2944x8 : Span degreeCountOK 2944 8 :=
  span_append (start := 2944) (lenA := 4) (lenB := 4) degreeCheck2944 degreeCheck2948
private theorem degreeInterval2952x8 : Span degreeCountOK 2952 8 :=
  span_append (start := 2952) (lenA := 4) (lenB := 4) degreeCheck2952 degreeCheck2956
private theorem degreeInterval2960x8 : Span degreeCountOK 2960 8 :=
  span_append (start := 2960) (lenA := 4) (lenB := 4) degreeCheck2960 degreeCheck2964
private theorem degreeInterval2968x8 : Span degreeCountOK 2968 8 :=
  span_append (start := 2968) (lenA := 4) (lenB := 4) degreeCheck2968 degreeCheck2972
private theorem degreeInterval2944x16 : Span degreeCountOK 2944 16 :=
  span_append (start := 2944) (lenA := 8) (lenB := 8) degreeInterval2944x8 degreeInterval2952x8
private theorem degreeInterval2960x16 : Span degreeCountOK 2960 16 :=
  span_append (start := 2960) (lenA := 8) (lenB := 8) degreeInterval2960x8 degreeInterval2968x8
private theorem degreeInterval2944x32 : Span degreeCountOK 2944 32 :=
  span_append (start := 2944) (lenA := 16) (lenB := 16) degreeInterval2944x16 degreeInterval2960x16
theorem degreeBlock2944 : Span degreeCountOK 2944 32 := degreeInterval2944x32
end BinaryDeletion.Frozen.BD01
