import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck2688 : Span degreeCountOK 2688 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2692 : Span degreeCountOK 2692 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2696 : Span degreeCountOK 2696 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2700 : Span degreeCountOK 2700 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2704 : Span degreeCountOK 2704 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2708 : Span degreeCountOK 2708 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2712 : Span degreeCountOK 2712 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2716 : Span degreeCountOK 2716 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval2688x8 : Span degreeCountOK 2688 8 :=
  span_append (start := 2688) (lenA := 4) (lenB := 4) degreeCheck2688 degreeCheck2692
private theorem degreeInterval2696x8 : Span degreeCountOK 2696 8 :=
  span_append (start := 2696) (lenA := 4) (lenB := 4) degreeCheck2696 degreeCheck2700
private theorem degreeInterval2704x8 : Span degreeCountOK 2704 8 :=
  span_append (start := 2704) (lenA := 4) (lenB := 4) degreeCheck2704 degreeCheck2708
private theorem degreeInterval2712x8 : Span degreeCountOK 2712 8 :=
  span_append (start := 2712) (lenA := 4) (lenB := 4) degreeCheck2712 degreeCheck2716
private theorem degreeInterval2688x16 : Span degreeCountOK 2688 16 :=
  span_append (start := 2688) (lenA := 8) (lenB := 8) degreeInterval2688x8 degreeInterval2696x8
private theorem degreeInterval2704x16 : Span degreeCountOK 2704 16 :=
  span_append (start := 2704) (lenA := 8) (lenB := 8) degreeInterval2704x8 degreeInterval2712x8
private theorem degreeInterval2688x32 : Span degreeCountOK 2688 32 :=
  span_append (start := 2688) (lenA := 16) (lenB := 16) degreeInterval2688x16 degreeInterval2704x16
theorem degreeBlock2688 : Span degreeCountOK 2688 32 := degreeInterval2688x32
end BinaryDeletion.Frozen.BD01
