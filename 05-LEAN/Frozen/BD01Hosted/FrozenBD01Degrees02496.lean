import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck2496 : Span degreeCountOK 2496 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2500 : Span degreeCountOK 2500 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2504 : Span degreeCountOK 2504 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2508 : Span degreeCountOK 2508 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2512 : Span degreeCountOK 2512 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2516 : Span degreeCountOK 2516 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2520 : Span degreeCountOK 2520 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2524 : Span degreeCountOK 2524 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval2496x8 : Span degreeCountOK 2496 8 :=
  span_append (start := 2496) (lenA := 4) (lenB := 4) degreeCheck2496 degreeCheck2500
private theorem degreeInterval2504x8 : Span degreeCountOK 2504 8 :=
  span_append (start := 2504) (lenA := 4) (lenB := 4) degreeCheck2504 degreeCheck2508
private theorem degreeInterval2512x8 : Span degreeCountOK 2512 8 :=
  span_append (start := 2512) (lenA := 4) (lenB := 4) degreeCheck2512 degreeCheck2516
private theorem degreeInterval2520x8 : Span degreeCountOK 2520 8 :=
  span_append (start := 2520) (lenA := 4) (lenB := 4) degreeCheck2520 degreeCheck2524
private theorem degreeInterval2496x16 : Span degreeCountOK 2496 16 :=
  span_append (start := 2496) (lenA := 8) (lenB := 8) degreeInterval2496x8 degreeInterval2504x8
private theorem degreeInterval2512x16 : Span degreeCountOK 2512 16 :=
  span_append (start := 2512) (lenA := 8) (lenB := 8) degreeInterval2512x8 degreeInterval2520x8
private theorem degreeInterval2496x32 : Span degreeCountOK 2496 32 :=
  span_append (start := 2496) (lenA := 16) (lenB := 16) degreeInterval2496x16 degreeInterval2512x16
theorem degreeBlock2496 : Span degreeCountOK 2496 32 := degreeInterval2496x32
end BinaryDeletion.Frozen.BD01
