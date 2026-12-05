import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck192 : Span degreeCountOK 192 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck196 : Span degreeCountOK 196 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck200 : Span degreeCountOK 200 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck204 : Span degreeCountOK 204 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck208 : Span degreeCountOK 208 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck212 : Span degreeCountOK 212 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck216 : Span degreeCountOK 216 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck220 : Span degreeCountOK 220 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval192x8 : Span degreeCountOK 192 8 :=
  span_append (start := 192) (lenA := 4) (lenB := 4) degreeCheck192 degreeCheck196
private theorem degreeInterval200x8 : Span degreeCountOK 200 8 :=
  span_append (start := 200) (lenA := 4) (lenB := 4) degreeCheck200 degreeCheck204
private theorem degreeInterval208x8 : Span degreeCountOK 208 8 :=
  span_append (start := 208) (lenA := 4) (lenB := 4) degreeCheck208 degreeCheck212
private theorem degreeInterval216x8 : Span degreeCountOK 216 8 :=
  span_append (start := 216) (lenA := 4) (lenB := 4) degreeCheck216 degreeCheck220
private theorem degreeInterval192x16 : Span degreeCountOK 192 16 :=
  span_append (start := 192) (lenA := 8) (lenB := 8) degreeInterval192x8 degreeInterval200x8
private theorem degreeInterval208x16 : Span degreeCountOK 208 16 :=
  span_append (start := 208) (lenA := 8) (lenB := 8) degreeInterval208x8 degreeInterval216x8
private theorem degreeInterval192x32 : Span degreeCountOK 192 32 :=
  span_append (start := 192) (lenA := 16) (lenB := 16) degreeInterval192x16 degreeInterval208x16
theorem degreeBlock192 : Span degreeCountOK 192 32 := degreeInterval192x32
end BinaryDeletion.Frozen.BD01
