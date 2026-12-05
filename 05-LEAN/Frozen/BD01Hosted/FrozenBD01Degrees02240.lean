import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck2240 : Span degreeCountOK 2240 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2244 : Span degreeCountOK 2244 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2248 : Span degreeCountOK 2248 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2252 : Span degreeCountOK 2252 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2256 : Span degreeCountOK 2256 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2260 : Span degreeCountOK 2260 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2264 : Span degreeCountOK 2264 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2268 : Span degreeCountOK 2268 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval2240x8 : Span degreeCountOK 2240 8 :=
  span_append (start := 2240) (lenA := 4) (lenB := 4) degreeCheck2240 degreeCheck2244
private theorem degreeInterval2248x8 : Span degreeCountOK 2248 8 :=
  span_append (start := 2248) (lenA := 4) (lenB := 4) degreeCheck2248 degreeCheck2252
private theorem degreeInterval2256x8 : Span degreeCountOK 2256 8 :=
  span_append (start := 2256) (lenA := 4) (lenB := 4) degreeCheck2256 degreeCheck2260
private theorem degreeInterval2264x8 : Span degreeCountOK 2264 8 :=
  span_append (start := 2264) (lenA := 4) (lenB := 4) degreeCheck2264 degreeCheck2268
private theorem degreeInterval2240x16 : Span degreeCountOK 2240 16 :=
  span_append (start := 2240) (lenA := 8) (lenB := 8) degreeInterval2240x8 degreeInterval2248x8
private theorem degreeInterval2256x16 : Span degreeCountOK 2256 16 :=
  span_append (start := 2256) (lenA := 8) (lenB := 8) degreeInterval2256x8 degreeInterval2264x8
private theorem degreeInterval2240x32 : Span degreeCountOK 2240 32 :=
  span_append (start := 2240) (lenA := 16) (lenB := 16) degreeInterval2240x16 degreeInterval2256x16
theorem degreeBlock2240 : Span degreeCountOK 2240 32 := degreeInterval2240x32
end BinaryDeletion.Frozen.BD01
