import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck3136 : Span degreeCountOK 3136 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3140 : Span degreeCountOK 3140 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3144 : Span degreeCountOK 3144 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3148 : Span degreeCountOK 3148 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3152 : Span degreeCountOK 3152 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3156 : Span degreeCountOK 3156 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3160 : Span degreeCountOK 3160 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3164 : Span degreeCountOK 3164 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval3136x8 : Span degreeCountOK 3136 8 :=
  span_append (start := 3136) (lenA := 4) (lenB := 4) degreeCheck3136 degreeCheck3140
private theorem degreeInterval3144x8 : Span degreeCountOK 3144 8 :=
  span_append (start := 3144) (lenA := 4) (lenB := 4) degreeCheck3144 degreeCheck3148
private theorem degreeInterval3152x8 : Span degreeCountOK 3152 8 :=
  span_append (start := 3152) (lenA := 4) (lenB := 4) degreeCheck3152 degreeCheck3156
private theorem degreeInterval3160x8 : Span degreeCountOK 3160 8 :=
  span_append (start := 3160) (lenA := 4) (lenB := 4) degreeCheck3160 degreeCheck3164
private theorem degreeInterval3136x16 : Span degreeCountOK 3136 16 :=
  span_append (start := 3136) (lenA := 8) (lenB := 8) degreeInterval3136x8 degreeInterval3144x8
private theorem degreeInterval3152x16 : Span degreeCountOK 3152 16 :=
  span_append (start := 3152) (lenA := 8) (lenB := 8) degreeInterval3152x8 degreeInterval3160x8
private theorem degreeInterval3136x32 : Span degreeCountOK 3136 32 :=
  span_append (start := 3136) (lenA := 16) (lenB := 16) degreeInterval3136x16 degreeInterval3152x16
theorem degreeBlock3136 : Span degreeCountOK 3136 32 := degreeInterval3136x32
end BinaryDeletion.Frozen.BD01
