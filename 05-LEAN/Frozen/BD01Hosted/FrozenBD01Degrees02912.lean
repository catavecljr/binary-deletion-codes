import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck2912 : Span degreeCountOK 2912 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2916 : Span degreeCountOK 2916 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2920 : Span degreeCountOK 2920 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2924 : Span degreeCountOK 2924 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2928 : Span degreeCountOK 2928 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2932 : Span degreeCountOK 2932 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2936 : Span degreeCountOK 2936 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2940 : Span degreeCountOK 2940 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval2912x8 : Span degreeCountOK 2912 8 :=
  span_append (start := 2912) (lenA := 4) (lenB := 4) degreeCheck2912 degreeCheck2916
private theorem degreeInterval2920x8 : Span degreeCountOK 2920 8 :=
  span_append (start := 2920) (lenA := 4) (lenB := 4) degreeCheck2920 degreeCheck2924
private theorem degreeInterval2928x8 : Span degreeCountOK 2928 8 :=
  span_append (start := 2928) (lenA := 4) (lenB := 4) degreeCheck2928 degreeCheck2932
private theorem degreeInterval2936x8 : Span degreeCountOK 2936 8 :=
  span_append (start := 2936) (lenA := 4) (lenB := 4) degreeCheck2936 degreeCheck2940
private theorem degreeInterval2912x16 : Span degreeCountOK 2912 16 :=
  span_append (start := 2912) (lenA := 8) (lenB := 8) degreeInterval2912x8 degreeInterval2920x8
private theorem degreeInterval2928x16 : Span degreeCountOK 2928 16 :=
  span_append (start := 2928) (lenA := 8) (lenB := 8) degreeInterval2928x8 degreeInterval2936x8
private theorem degreeInterval2912x32 : Span degreeCountOK 2912 32 :=
  span_append (start := 2912) (lenA := 16) (lenB := 16) degreeInterval2912x16 degreeInterval2928x16
theorem degreeBlock2912 : Span degreeCountOK 2912 32 := degreeInterval2912x32
end BinaryDeletion.Frozen.BD01
