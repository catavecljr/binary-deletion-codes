import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck224 : Span degreeCountOK 224 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck228 : Span degreeCountOK 228 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck232 : Span degreeCountOK 232 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck236 : Span degreeCountOK 236 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck240 : Span degreeCountOK 240 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck244 : Span degreeCountOK 244 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck248 : Span degreeCountOK 248 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck252 : Span degreeCountOK 252 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval224x8 : Span degreeCountOK 224 8 :=
  span_append (start := 224) (lenA := 4) (lenB := 4) degreeCheck224 degreeCheck228
private theorem degreeInterval232x8 : Span degreeCountOK 232 8 :=
  span_append (start := 232) (lenA := 4) (lenB := 4) degreeCheck232 degreeCheck236
private theorem degreeInterval240x8 : Span degreeCountOK 240 8 :=
  span_append (start := 240) (lenA := 4) (lenB := 4) degreeCheck240 degreeCheck244
private theorem degreeInterval248x8 : Span degreeCountOK 248 8 :=
  span_append (start := 248) (lenA := 4) (lenB := 4) degreeCheck248 degreeCheck252
private theorem degreeInterval224x16 : Span degreeCountOK 224 16 :=
  span_append (start := 224) (lenA := 8) (lenB := 8) degreeInterval224x8 degreeInterval232x8
private theorem degreeInterval240x16 : Span degreeCountOK 240 16 :=
  span_append (start := 240) (lenA := 8) (lenB := 8) degreeInterval240x8 degreeInterval248x8
private theorem degreeInterval224x32 : Span degreeCountOK 224 32 :=
  span_append (start := 224) (lenA := 16) (lenB := 16) degreeInterval224x16 degreeInterval240x16
theorem degreeBlock224 : Span degreeCountOK 224 32 := degreeInterval224x32
end BinaryDeletion.Frozen.BD01
