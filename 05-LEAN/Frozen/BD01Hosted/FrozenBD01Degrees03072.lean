import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck3072 : Span degreeCountOK 3072 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3076 : Span degreeCountOK 3076 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3080 : Span degreeCountOK 3080 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3084 : Span degreeCountOK 3084 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3088 : Span degreeCountOK 3088 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3092 : Span degreeCountOK 3092 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3096 : Span degreeCountOK 3096 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3100 : Span degreeCountOK 3100 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval3072x8 : Span degreeCountOK 3072 8 :=
  span_append (start := 3072) (lenA := 4) (lenB := 4) degreeCheck3072 degreeCheck3076
private theorem degreeInterval3080x8 : Span degreeCountOK 3080 8 :=
  span_append (start := 3080) (lenA := 4) (lenB := 4) degreeCheck3080 degreeCheck3084
private theorem degreeInterval3088x8 : Span degreeCountOK 3088 8 :=
  span_append (start := 3088) (lenA := 4) (lenB := 4) degreeCheck3088 degreeCheck3092
private theorem degreeInterval3096x8 : Span degreeCountOK 3096 8 :=
  span_append (start := 3096) (lenA := 4) (lenB := 4) degreeCheck3096 degreeCheck3100
private theorem degreeInterval3072x16 : Span degreeCountOK 3072 16 :=
  span_append (start := 3072) (lenA := 8) (lenB := 8) degreeInterval3072x8 degreeInterval3080x8
private theorem degreeInterval3088x16 : Span degreeCountOK 3088 16 :=
  span_append (start := 3088) (lenA := 8) (lenB := 8) degreeInterval3088x8 degreeInterval3096x8
private theorem degreeInterval3072x32 : Span degreeCountOK 3072 32 :=
  span_append (start := 3072) (lenA := 16) (lenB := 16) degreeInterval3072x16 degreeInterval3088x16
theorem degreeBlock3072 : Span degreeCountOK 3072 32 := degreeInterval3072x32
end BinaryDeletion.Frozen.BD01
