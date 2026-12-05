import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck3200 : Span degreeCountOK 3200 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3204 : Span degreeCountOK 3204 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3208 : Span degreeCountOK 3208 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3212 : Span degreeCountOK 3212 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3216 : Span degreeCountOK 3216 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3220 : Span degreeCountOK 3220 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3224 : Span degreeCountOK 3224 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3228 : Span degreeCountOK 3228 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval3200x8 : Span degreeCountOK 3200 8 :=
  span_append (start := 3200) (lenA := 4) (lenB := 4) degreeCheck3200 degreeCheck3204
private theorem degreeInterval3208x8 : Span degreeCountOK 3208 8 :=
  span_append (start := 3208) (lenA := 4) (lenB := 4) degreeCheck3208 degreeCheck3212
private theorem degreeInterval3216x8 : Span degreeCountOK 3216 8 :=
  span_append (start := 3216) (lenA := 4) (lenB := 4) degreeCheck3216 degreeCheck3220
private theorem degreeInterval3224x8 : Span degreeCountOK 3224 8 :=
  span_append (start := 3224) (lenA := 4) (lenB := 4) degreeCheck3224 degreeCheck3228
private theorem degreeInterval3200x16 : Span degreeCountOK 3200 16 :=
  span_append (start := 3200) (lenA := 8) (lenB := 8) degreeInterval3200x8 degreeInterval3208x8
private theorem degreeInterval3216x16 : Span degreeCountOK 3216 16 :=
  span_append (start := 3216) (lenA := 8) (lenB := 8) degreeInterval3216x8 degreeInterval3224x8
private theorem degreeInterval3200x32 : Span degreeCountOK 3200 32 :=
  span_append (start := 3200) (lenA := 16) (lenB := 16) degreeInterval3200x16 degreeInterval3216x16
theorem degreeBlock3200 : Span degreeCountOK 3200 32 := degreeInterval3200x32
end BinaryDeletion.Frozen.BD01
