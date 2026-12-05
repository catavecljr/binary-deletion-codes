import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck2784 : Span degreeCountOK 2784 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2788 : Span degreeCountOK 2788 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2792 : Span degreeCountOK 2792 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2796 : Span degreeCountOK 2796 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2800 : Span degreeCountOK 2800 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2804 : Span degreeCountOK 2804 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2808 : Span degreeCountOK 2808 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2812 : Span degreeCountOK 2812 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval2784x8 : Span degreeCountOK 2784 8 :=
  span_append (start := 2784) (lenA := 4) (lenB := 4) degreeCheck2784 degreeCheck2788
private theorem degreeInterval2792x8 : Span degreeCountOK 2792 8 :=
  span_append (start := 2792) (lenA := 4) (lenB := 4) degreeCheck2792 degreeCheck2796
private theorem degreeInterval2800x8 : Span degreeCountOK 2800 8 :=
  span_append (start := 2800) (lenA := 4) (lenB := 4) degreeCheck2800 degreeCheck2804
private theorem degreeInterval2808x8 : Span degreeCountOK 2808 8 :=
  span_append (start := 2808) (lenA := 4) (lenB := 4) degreeCheck2808 degreeCheck2812
private theorem degreeInterval2784x16 : Span degreeCountOK 2784 16 :=
  span_append (start := 2784) (lenA := 8) (lenB := 8) degreeInterval2784x8 degreeInterval2792x8
private theorem degreeInterval2800x16 : Span degreeCountOK 2800 16 :=
  span_append (start := 2800) (lenA := 8) (lenB := 8) degreeInterval2800x8 degreeInterval2808x8
private theorem degreeInterval2784x32 : Span degreeCountOK 2784 32 :=
  span_append (start := 2784) (lenA := 16) (lenB := 16) degreeInterval2784x16 degreeInterval2800x16
theorem degreeBlock2784 : Span degreeCountOK 2784 32 := degreeInterval2784x32
end BinaryDeletion.Frozen.BD01
