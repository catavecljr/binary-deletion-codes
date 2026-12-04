import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck2464 : Span degreeCountOK 2464 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2468 : Span degreeCountOK 2468 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2472 : Span degreeCountOK 2472 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2476 : Span degreeCountOK 2476 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2480 : Span degreeCountOK 2480 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2484 : Span degreeCountOK 2484 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2488 : Span degreeCountOK 2488 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2492 : Span degreeCountOK 2492 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval2464x8 : Span degreeCountOK 2464 8 :=
  span_append (start := 2464) (lenA := 4) (lenB := 4) degreeCheck2464 degreeCheck2468
private theorem degreeInterval2472x8 : Span degreeCountOK 2472 8 :=
  span_append (start := 2472) (lenA := 4) (lenB := 4) degreeCheck2472 degreeCheck2476
private theorem degreeInterval2480x8 : Span degreeCountOK 2480 8 :=
  span_append (start := 2480) (lenA := 4) (lenB := 4) degreeCheck2480 degreeCheck2484
private theorem degreeInterval2488x8 : Span degreeCountOK 2488 8 :=
  span_append (start := 2488) (lenA := 4) (lenB := 4) degreeCheck2488 degreeCheck2492
private theorem degreeInterval2464x16 : Span degreeCountOK 2464 16 :=
  span_append (start := 2464) (lenA := 8) (lenB := 8) degreeInterval2464x8 degreeInterval2472x8
private theorem degreeInterval2480x16 : Span degreeCountOK 2480 16 :=
  span_append (start := 2480) (lenA := 8) (lenB := 8) degreeInterval2480x8 degreeInterval2488x8
private theorem degreeInterval2464x32 : Span degreeCountOK 2464 32 :=
  span_append (start := 2464) (lenA := 16) (lenB := 16) degreeInterval2464x16 degreeInterval2480x16
theorem degreeBlock2464 : Span degreeCountOK 2464 32 := degreeInterval2464x32
end BinaryDeletion.Frozen.BD01
