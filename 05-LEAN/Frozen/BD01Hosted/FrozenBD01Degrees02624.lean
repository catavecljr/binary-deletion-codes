import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck2624 : Span degreeCountOK 2624 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2628 : Span degreeCountOK 2628 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2632 : Span degreeCountOK 2632 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2636 : Span degreeCountOK 2636 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2640 : Span degreeCountOK 2640 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2644 : Span degreeCountOK 2644 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2648 : Span degreeCountOK 2648 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2652 : Span degreeCountOK 2652 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval2624x8 : Span degreeCountOK 2624 8 :=
  span_append (start := 2624) (lenA := 4) (lenB := 4) degreeCheck2624 degreeCheck2628
private theorem degreeInterval2632x8 : Span degreeCountOK 2632 8 :=
  span_append (start := 2632) (lenA := 4) (lenB := 4) degreeCheck2632 degreeCheck2636
private theorem degreeInterval2640x8 : Span degreeCountOK 2640 8 :=
  span_append (start := 2640) (lenA := 4) (lenB := 4) degreeCheck2640 degreeCheck2644
private theorem degreeInterval2648x8 : Span degreeCountOK 2648 8 :=
  span_append (start := 2648) (lenA := 4) (lenB := 4) degreeCheck2648 degreeCheck2652
private theorem degreeInterval2624x16 : Span degreeCountOK 2624 16 :=
  span_append (start := 2624) (lenA := 8) (lenB := 8) degreeInterval2624x8 degreeInterval2632x8
private theorem degreeInterval2640x16 : Span degreeCountOK 2640 16 :=
  span_append (start := 2640) (lenA := 8) (lenB := 8) degreeInterval2640x8 degreeInterval2648x8
private theorem degreeInterval2624x32 : Span degreeCountOK 2624 32 :=
  span_append (start := 2624) (lenA := 16) (lenB := 16) degreeInterval2624x16 degreeInterval2640x16
theorem degreeBlock2624 : Span degreeCountOK 2624 32 := degreeInterval2624x32
end BinaryDeletion.Frozen.BD01
