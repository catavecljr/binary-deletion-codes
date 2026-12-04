import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck2208 : Span degreeCountOK 2208 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2212 : Span degreeCountOK 2212 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2216 : Span degreeCountOK 2216 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2220 : Span degreeCountOK 2220 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2224 : Span degreeCountOK 2224 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2228 : Span degreeCountOK 2228 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2232 : Span degreeCountOK 2232 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2236 : Span degreeCountOK 2236 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval2208x8 : Span degreeCountOK 2208 8 :=
  span_append (start := 2208) (lenA := 4) (lenB := 4) degreeCheck2208 degreeCheck2212
private theorem degreeInterval2216x8 : Span degreeCountOK 2216 8 :=
  span_append (start := 2216) (lenA := 4) (lenB := 4) degreeCheck2216 degreeCheck2220
private theorem degreeInterval2224x8 : Span degreeCountOK 2224 8 :=
  span_append (start := 2224) (lenA := 4) (lenB := 4) degreeCheck2224 degreeCheck2228
private theorem degreeInterval2232x8 : Span degreeCountOK 2232 8 :=
  span_append (start := 2232) (lenA := 4) (lenB := 4) degreeCheck2232 degreeCheck2236
private theorem degreeInterval2208x16 : Span degreeCountOK 2208 16 :=
  span_append (start := 2208) (lenA := 8) (lenB := 8) degreeInterval2208x8 degreeInterval2216x8
private theorem degreeInterval2224x16 : Span degreeCountOK 2224 16 :=
  span_append (start := 2224) (lenA := 8) (lenB := 8) degreeInterval2224x8 degreeInterval2232x8
private theorem degreeInterval2208x32 : Span degreeCountOK 2208 32 :=
  span_append (start := 2208) (lenA := 16) (lenB := 16) degreeInterval2208x16 degreeInterval2224x16
theorem degreeBlock2208 : Span degreeCountOK 2208 32 := degreeInterval2208x32
end BinaryDeletion.Frozen.BD01
