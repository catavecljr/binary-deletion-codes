import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck2560 : Span degreeCountOK 2560 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2564 : Span degreeCountOK 2564 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2568 : Span degreeCountOK 2568 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2572 : Span degreeCountOK 2572 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2576 : Span degreeCountOK 2576 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2580 : Span degreeCountOK 2580 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2584 : Span degreeCountOK 2584 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2588 : Span degreeCountOK 2588 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval2560x8 : Span degreeCountOK 2560 8 :=
  span_append (start := 2560) (lenA := 4) (lenB := 4) degreeCheck2560 degreeCheck2564
private theorem degreeInterval2568x8 : Span degreeCountOK 2568 8 :=
  span_append (start := 2568) (lenA := 4) (lenB := 4) degreeCheck2568 degreeCheck2572
private theorem degreeInterval2576x8 : Span degreeCountOK 2576 8 :=
  span_append (start := 2576) (lenA := 4) (lenB := 4) degreeCheck2576 degreeCheck2580
private theorem degreeInterval2584x8 : Span degreeCountOK 2584 8 :=
  span_append (start := 2584) (lenA := 4) (lenB := 4) degreeCheck2584 degreeCheck2588
private theorem degreeInterval2560x16 : Span degreeCountOK 2560 16 :=
  span_append (start := 2560) (lenA := 8) (lenB := 8) degreeInterval2560x8 degreeInterval2568x8
private theorem degreeInterval2576x16 : Span degreeCountOK 2576 16 :=
  span_append (start := 2576) (lenA := 8) (lenB := 8) degreeInterval2576x8 degreeInterval2584x8
private theorem degreeInterval2560x32 : Span degreeCountOK 2560 32 :=
  span_append (start := 2560) (lenA := 16) (lenB := 16) degreeInterval2560x16 degreeInterval2576x16
theorem degreeBlock2560 : Span degreeCountOK 2560 32 := degreeInterval2560x32
end BinaryDeletion.Frozen.BD01
