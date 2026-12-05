import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck2304 : Span degreeCountOK 2304 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2308 : Span degreeCountOK 2308 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2312 : Span degreeCountOK 2312 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2316 : Span degreeCountOK 2316 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2320 : Span degreeCountOK 2320 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2324 : Span degreeCountOK 2324 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2328 : Span degreeCountOK 2328 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2332 : Span degreeCountOK 2332 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval2304x8 : Span degreeCountOK 2304 8 :=
  span_append (start := 2304) (lenA := 4) (lenB := 4) degreeCheck2304 degreeCheck2308
private theorem degreeInterval2312x8 : Span degreeCountOK 2312 8 :=
  span_append (start := 2312) (lenA := 4) (lenB := 4) degreeCheck2312 degreeCheck2316
private theorem degreeInterval2320x8 : Span degreeCountOK 2320 8 :=
  span_append (start := 2320) (lenA := 4) (lenB := 4) degreeCheck2320 degreeCheck2324
private theorem degreeInterval2328x8 : Span degreeCountOK 2328 8 :=
  span_append (start := 2328) (lenA := 4) (lenB := 4) degreeCheck2328 degreeCheck2332
private theorem degreeInterval2304x16 : Span degreeCountOK 2304 16 :=
  span_append (start := 2304) (lenA := 8) (lenB := 8) degreeInterval2304x8 degreeInterval2312x8
private theorem degreeInterval2320x16 : Span degreeCountOK 2320 16 :=
  span_append (start := 2320) (lenA := 8) (lenB := 8) degreeInterval2320x8 degreeInterval2328x8
private theorem degreeInterval2304x32 : Span degreeCountOK 2304 32 :=
  span_append (start := 2304) (lenA := 16) (lenB := 16) degreeInterval2304x16 degreeInterval2320x16
theorem degreeBlock2304 : Span degreeCountOK 2304 32 := degreeInterval2304x32
end BinaryDeletion.Frozen.BD01
