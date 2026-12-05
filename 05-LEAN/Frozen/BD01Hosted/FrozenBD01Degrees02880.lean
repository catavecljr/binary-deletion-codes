import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck2880 : Span degreeCountOK 2880 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2884 : Span degreeCountOK 2884 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2888 : Span degreeCountOK 2888 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2892 : Span degreeCountOK 2892 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2896 : Span degreeCountOK 2896 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2900 : Span degreeCountOK 2900 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2904 : Span degreeCountOK 2904 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2908 : Span degreeCountOK 2908 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval2880x8 : Span degreeCountOK 2880 8 :=
  span_append (start := 2880) (lenA := 4) (lenB := 4) degreeCheck2880 degreeCheck2884
private theorem degreeInterval2888x8 : Span degreeCountOK 2888 8 :=
  span_append (start := 2888) (lenA := 4) (lenB := 4) degreeCheck2888 degreeCheck2892
private theorem degreeInterval2896x8 : Span degreeCountOK 2896 8 :=
  span_append (start := 2896) (lenA := 4) (lenB := 4) degreeCheck2896 degreeCheck2900
private theorem degreeInterval2904x8 : Span degreeCountOK 2904 8 :=
  span_append (start := 2904) (lenA := 4) (lenB := 4) degreeCheck2904 degreeCheck2908
private theorem degreeInterval2880x16 : Span degreeCountOK 2880 16 :=
  span_append (start := 2880) (lenA := 8) (lenB := 8) degreeInterval2880x8 degreeInterval2888x8
private theorem degreeInterval2896x16 : Span degreeCountOK 2896 16 :=
  span_append (start := 2896) (lenA := 8) (lenB := 8) degreeInterval2896x8 degreeInterval2904x8
private theorem degreeInterval2880x32 : Span degreeCountOK 2880 32 :=
  span_append (start := 2880) (lenA := 16) (lenB := 16) degreeInterval2880x16 degreeInterval2896x16
theorem degreeBlock2880 : Span degreeCountOK 2880 32 := degreeInterval2880x32
end BinaryDeletion.Frozen.BD01
