import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck2752 : Span degreeCountOK 2752 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2756 : Span degreeCountOK 2756 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2760 : Span degreeCountOK 2760 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2764 : Span degreeCountOK 2764 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2768 : Span degreeCountOK 2768 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2772 : Span degreeCountOK 2772 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2776 : Span degreeCountOK 2776 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2780 : Span degreeCountOK 2780 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval2752x8 : Span degreeCountOK 2752 8 :=
  span_append (start := 2752) (lenA := 4) (lenB := 4) degreeCheck2752 degreeCheck2756
private theorem degreeInterval2760x8 : Span degreeCountOK 2760 8 :=
  span_append (start := 2760) (lenA := 4) (lenB := 4) degreeCheck2760 degreeCheck2764
private theorem degreeInterval2768x8 : Span degreeCountOK 2768 8 :=
  span_append (start := 2768) (lenA := 4) (lenB := 4) degreeCheck2768 degreeCheck2772
private theorem degreeInterval2776x8 : Span degreeCountOK 2776 8 :=
  span_append (start := 2776) (lenA := 4) (lenB := 4) degreeCheck2776 degreeCheck2780
private theorem degreeInterval2752x16 : Span degreeCountOK 2752 16 :=
  span_append (start := 2752) (lenA := 8) (lenB := 8) degreeInterval2752x8 degreeInterval2760x8
private theorem degreeInterval2768x16 : Span degreeCountOK 2768 16 :=
  span_append (start := 2768) (lenA := 8) (lenB := 8) degreeInterval2768x8 degreeInterval2776x8
private theorem degreeInterval2752x32 : Span degreeCountOK 2752 32 :=
  span_append (start := 2752) (lenA := 16) (lenB := 16) degreeInterval2752x16 degreeInterval2768x16
theorem degreeBlock2752 : Span degreeCountOK 2752 32 := degreeInterval2752x32
end BinaryDeletion.Frozen.BD01
