import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck2656 : Span degreeCountOK 2656 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2660 : Span degreeCountOK 2660 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2664 : Span degreeCountOK 2664 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2668 : Span degreeCountOK 2668 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2672 : Span degreeCountOK 2672 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2676 : Span degreeCountOK 2676 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2680 : Span degreeCountOK 2680 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2684 : Span degreeCountOK 2684 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval2656x8 : Span degreeCountOK 2656 8 :=
  span_append (start := 2656) (lenA := 4) (lenB := 4) degreeCheck2656 degreeCheck2660
private theorem degreeInterval2664x8 : Span degreeCountOK 2664 8 :=
  span_append (start := 2664) (lenA := 4) (lenB := 4) degreeCheck2664 degreeCheck2668
private theorem degreeInterval2672x8 : Span degreeCountOK 2672 8 :=
  span_append (start := 2672) (lenA := 4) (lenB := 4) degreeCheck2672 degreeCheck2676
private theorem degreeInterval2680x8 : Span degreeCountOK 2680 8 :=
  span_append (start := 2680) (lenA := 4) (lenB := 4) degreeCheck2680 degreeCheck2684
private theorem degreeInterval2656x16 : Span degreeCountOK 2656 16 :=
  span_append (start := 2656) (lenA := 8) (lenB := 8) degreeInterval2656x8 degreeInterval2664x8
private theorem degreeInterval2672x16 : Span degreeCountOK 2672 16 :=
  span_append (start := 2672) (lenA := 8) (lenB := 8) degreeInterval2672x8 degreeInterval2680x8
private theorem degreeInterval2656x32 : Span degreeCountOK 2656 32 :=
  span_append (start := 2656) (lenA := 16) (lenB := 16) degreeInterval2656x16 degreeInterval2672x16
theorem degreeBlock2656 : Span degreeCountOK 2656 32 := degreeInterval2656x32
end BinaryDeletion.Frozen.BD01
