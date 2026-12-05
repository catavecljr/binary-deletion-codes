import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck2816 : Span degreeCountOK 2816 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2820 : Span degreeCountOK 2820 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2824 : Span degreeCountOK 2824 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2828 : Span degreeCountOK 2828 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2832 : Span degreeCountOK 2832 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2836 : Span degreeCountOK 2836 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2840 : Span degreeCountOK 2840 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2844 : Span degreeCountOK 2844 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval2816x8 : Span degreeCountOK 2816 8 :=
  span_append (start := 2816) (lenA := 4) (lenB := 4) degreeCheck2816 degreeCheck2820
private theorem degreeInterval2824x8 : Span degreeCountOK 2824 8 :=
  span_append (start := 2824) (lenA := 4) (lenB := 4) degreeCheck2824 degreeCheck2828
private theorem degreeInterval2832x8 : Span degreeCountOK 2832 8 :=
  span_append (start := 2832) (lenA := 4) (lenB := 4) degreeCheck2832 degreeCheck2836
private theorem degreeInterval2840x8 : Span degreeCountOK 2840 8 :=
  span_append (start := 2840) (lenA := 4) (lenB := 4) degreeCheck2840 degreeCheck2844
private theorem degreeInterval2816x16 : Span degreeCountOK 2816 16 :=
  span_append (start := 2816) (lenA := 8) (lenB := 8) degreeInterval2816x8 degreeInterval2824x8
private theorem degreeInterval2832x16 : Span degreeCountOK 2832 16 :=
  span_append (start := 2832) (lenA := 8) (lenB := 8) degreeInterval2832x8 degreeInterval2840x8
private theorem degreeInterval2816x32 : Span degreeCountOK 2816 32 :=
  span_append (start := 2816) (lenA := 16) (lenB := 16) degreeInterval2816x16 degreeInterval2832x16
theorem degreeBlock2816 : Span degreeCountOK 2816 32 := degreeInterval2816x32
end BinaryDeletion.Frozen.BD01
