import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck2432 : Span degreeCountOK 2432 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2436 : Span degreeCountOK 2436 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2440 : Span degreeCountOK 2440 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2444 : Span degreeCountOK 2444 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2448 : Span degreeCountOK 2448 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2452 : Span degreeCountOK 2452 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2456 : Span degreeCountOK 2456 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2460 : Span degreeCountOK 2460 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval2432x8 : Span degreeCountOK 2432 8 :=
  span_append (start := 2432) (lenA := 4) (lenB := 4) degreeCheck2432 degreeCheck2436
private theorem degreeInterval2440x8 : Span degreeCountOK 2440 8 :=
  span_append (start := 2440) (lenA := 4) (lenB := 4) degreeCheck2440 degreeCheck2444
private theorem degreeInterval2448x8 : Span degreeCountOK 2448 8 :=
  span_append (start := 2448) (lenA := 4) (lenB := 4) degreeCheck2448 degreeCheck2452
private theorem degreeInterval2456x8 : Span degreeCountOK 2456 8 :=
  span_append (start := 2456) (lenA := 4) (lenB := 4) degreeCheck2456 degreeCheck2460
private theorem degreeInterval2432x16 : Span degreeCountOK 2432 16 :=
  span_append (start := 2432) (lenA := 8) (lenB := 8) degreeInterval2432x8 degreeInterval2440x8
private theorem degreeInterval2448x16 : Span degreeCountOK 2448 16 :=
  span_append (start := 2448) (lenA := 8) (lenB := 8) degreeInterval2448x8 degreeInterval2456x8
private theorem degreeInterval2432x32 : Span degreeCountOK 2432 32 :=
  span_append (start := 2432) (lenA := 16) (lenB := 16) degreeInterval2432x16 degreeInterval2448x16
theorem degreeBlock2432 : Span degreeCountOK 2432 32 := degreeInterval2432x32
end BinaryDeletion.Frozen.BD01
