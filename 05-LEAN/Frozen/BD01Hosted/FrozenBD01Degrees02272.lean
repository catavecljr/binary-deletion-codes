import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck2272 : Span degreeCountOK 2272 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2276 : Span degreeCountOK 2276 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2280 : Span degreeCountOK 2280 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2284 : Span degreeCountOK 2284 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2288 : Span degreeCountOK 2288 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2292 : Span degreeCountOK 2292 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2296 : Span degreeCountOK 2296 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2300 : Span degreeCountOK 2300 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval2272x8 : Span degreeCountOK 2272 8 :=
  span_append (start := 2272) (lenA := 4) (lenB := 4) degreeCheck2272 degreeCheck2276
private theorem degreeInterval2280x8 : Span degreeCountOK 2280 8 :=
  span_append (start := 2280) (lenA := 4) (lenB := 4) degreeCheck2280 degreeCheck2284
private theorem degreeInterval2288x8 : Span degreeCountOK 2288 8 :=
  span_append (start := 2288) (lenA := 4) (lenB := 4) degreeCheck2288 degreeCheck2292
private theorem degreeInterval2296x8 : Span degreeCountOK 2296 8 :=
  span_append (start := 2296) (lenA := 4) (lenB := 4) degreeCheck2296 degreeCheck2300
private theorem degreeInterval2272x16 : Span degreeCountOK 2272 16 :=
  span_append (start := 2272) (lenA := 8) (lenB := 8) degreeInterval2272x8 degreeInterval2280x8
private theorem degreeInterval2288x16 : Span degreeCountOK 2288 16 :=
  span_append (start := 2288) (lenA := 8) (lenB := 8) degreeInterval2288x8 degreeInterval2296x8
private theorem degreeInterval2272x32 : Span degreeCountOK 2272 32 :=
  span_append (start := 2272) (lenA := 16) (lenB := 16) degreeInterval2272x16 degreeInterval2288x16
theorem degreeBlock2272 : Span degreeCountOK 2272 32 := degreeInterval2272x32
end BinaryDeletion.Frozen.BD01
