import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck2720 : Span degreeCountOK 2720 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2724 : Span degreeCountOK 2724 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2728 : Span degreeCountOK 2728 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2732 : Span degreeCountOK 2732 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2736 : Span degreeCountOK 2736 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2740 : Span degreeCountOK 2740 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2744 : Span degreeCountOK 2744 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2748 : Span degreeCountOK 2748 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval2720x8 : Span degreeCountOK 2720 8 :=
  span_append (start := 2720) (lenA := 4) (lenB := 4) degreeCheck2720 degreeCheck2724
private theorem degreeInterval2728x8 : Span degreeCountOK 2728 8 :=
  span_append (start := 2728) (lenA := 4) (lenB := 4) degreeCheck2728 degreeCheck2732
private theorem degreeInterval2736x8 : Span degreeCountOK 2736 8 :=
  span_append (start := 2736) (lenA := 4) (lenB := 4) degreeCheck2736 degreeCheck2740
private theorem degreeInterval2744x8 : Span degreeCountOK 2744 8 :=
  span_append (start := 2744) (lenA := 4) (lenB := 4) degreeCheck2744 degreeCheck2748
private theorem degreeInterval2720x16 : Span degreeCountOK 2720 16 :=
  span_append (start := 2720) (lenA := 8) (lenB := 8) degreeInterval2720x8 degreeInterval2728x8
private theorem degreeInterval2736x16 : Span degreeCountOK 2736 16 :=
  span_append (start := 2736) (lenA := 8) (lenB := 8) degreeInterval2736x8 degreeInterval2744x8
private theorem degreeInterval2720x32 : Span degreeCountOK 2720 32 :=
  span_append (start := 2720) (lenA := 16) (lenB := 16) degreeInterval2720x16 degreeInterval2736x16
theorem degreeBlock2720 : Span degreeCountOK 2720 32 := degreeInterval2720x32
end BinaryDeletion.Frozen.BD01
