import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck896 : Span degreeCountOK 896 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck900 : Span degreeCountOK 900 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck904 : Span degreeCountOK 904 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck908 : Span degreeCountOK 908 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck912 : Span degreeCountOK 912 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck916 : Span degreeCountOK 916 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck920 : Span degreeCountOK 920 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck924 : Span degreeCountOK 924 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval896x8 : Span degreeCountOK 896 8 :=
  span_append (start := 896) (lenA := 4) (lenB := 4) degreeCheck896 degreeCheck900
private theorem degreeInterval904x8 : Span degreeCountOK 904 8 :=
  span_append (start := 904) (lenA := 4) (lenB := 4) degreeCheck904 degreeCheck908
private theorem degreeInterval912x8 : Span degreeCountOK 912 8 :=
  span_append (start := 912) (lenA := 4) (lenB := 4) degreeCheck912 degreeCheck916
private theorem degreeInterval920x8 : Span degreeCountOK 920 8 :=
  span_append (start := 920) (lenA := 4) (lenB := 4) degreeCheck920 degreeCheck924
private theorem degreeInterval896x16 : Span degreeCountOK 896 16 :=
  span_append (start := 896) (lenA := 8) (lenB := 8) degreeInterval896x8 degreeInterval904x8
private theorem degreeInterval912x16 : Span degreeCountOK 912 16 :=
  span_append (start := 912) (lenA := 8) (lenB := 8) degreeInterval912x8 degreeInterval920x8
private theorem degreeInterval896x32 : Span degreeCountOK 896 32 :=
  span_append (start := 896) (lenA := 16) (lenB := 16) degreeInterval896x16 degreeInterval912x16
theorem degreeBlock896 : Span degreeCountOK 896 32 := degreeInterval896x32
end BinaryDeletion.Frozen.BD01
