import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck2976 : Span degreeCountOK 2976 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2980 : Span degreeCountOK 2980 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2984 : Span degreeCountOK 2984 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2988 : Span degreeCountOK 2988 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2992 : Span degreeCountOK 2992 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2996 : Span degreeCountOK 2996 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3000 : Span degreeCountOK 3000 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3004 : Span degreeCountOK 3004 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval2976x8 : Span degreeCountOK 2976 8 :=
  span_append (start := 2976) (lenA := 4) (lenB := 4) degreeCheck2976 degreeCheck2980
private theorem degreeInterval2984x8 : Span degreeCountOK 2984 8 :=
  span_append (start := 2984) (lenA := 4) (lenB := 4) degreeCheck2984 degreeCheck2988
private theorem degreeInterval2992x8 : Span degreeCountOK 2992 8 :=
  span_append (start := 2992) (lenA := 4) (lenB := 4) degreeCheck2992 degreeCheck2996
private theorem degreeInterval3000x8 : Span degreeCountOK 3000 8 :=
  span_append (start := 3000) (lenA := 4) (lenB := 4) degreeCheck3000 degreeCheck3004
private theorem degreeInterval2976x16 : Span degreeCountOK 2976 16 :=
  span_append (start := 2976) (lenA := 8) (lenB := 8) degreeInterval2976x8 degreeInterval2984x8
private theorem degreeInterval2992x16 : Span degreeCountOK 2992 16 :=
  span_append (start := 2992) (lenA := 8) (lenB := 8) degreeInterval2992x8 degreeInterval3000x8
private theorem degreeInterval2976x32 : Span degreeCountOK 2976 32 :=
  span_append (start := 2976) (lenA := 16) (lenB := 16) degreeInterval2976x16 degreeInterval2992x16
theorem degreeBlock2976 : Span degreeCountOK 2976 32 := degreeInterval2976x32
end BinaryDeletion.Frozen.BD01
