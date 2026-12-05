import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck3008 : Span degreeCountOK 3008 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3012 : Span degreeCountOK 3012 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3016 : Span degreeCountOK 3016 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3020 : Span degreeCountOK 3020 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3024 : Span degreeCountOK 3024 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3028 : Span degreeCountOK 3028 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3032 : Span degreeCountOK 3032 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3036 : Span degreeCountOK 3036 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval3008x8 : Span degreeCountOK 3008 8 :=
  span_append (start := 3008) (lenA := 4) (lenB := 4) degreeCheck3008 degreeCheck3012
private theorem degreeInterval3016x8 : Span degreeCountOK 3016 8 :=
  span_append (start := 3016) (lenA := 4) (lenB := 4) degreeCheck3016 degreeCheck3020
private theorem degreeInterval3024x8 : Span degreeCountOK 3024 8 :=
  span_append (start := 3024) (lenA := 4) (lenB := 4) degreeCheck3024 degreeCheck3028
private theorem degreeInterval3032x8 : Span degreeCountOK 3032 8 :=
  span_append (start := 3032) (lenA := 4) (lenB := 4) degreeCheck3032 degreeCheck3036
private theorem degreeInterval3008x16 : Span degreeCountOK 3008 16 :=
  span_append (start := 3008) (lenA := 8) (lenB := 8) degreeInterval3008x8 degreeInterval3016x8
private theorem degreeInterval3024x16 : Span degreeCountOK 3024 16 :=
  span_append (start := 3024) (lenA := 8) (lenB := 8) degreeInterval3024x8 degreeInterval3032x8
private theorem degreeInterval3008x32 : Span degreeCountOK 3008 32 :=
  span_append (start := 3008) (lenA := 16) (lenB := 16) degreeInterval3008x16 degreeInterval3024x16
theorem degreeBlock3008 : Span degreeCountOK 3008 32 := degreeInterval3008x32
end BinaryDeletion.Frozen.BD01
