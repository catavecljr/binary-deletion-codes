import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck2176 : Span degreeCountOK 2176 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2180 : Span degreeCountOK 2180 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2184 : Span degreeCountOK 2184 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2188 : Span degreeCountOK 2188 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2192 : Span degreeCountOK 2192 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2196 : Span degreeCountOK 2196 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2200 : Span degreeCountOK 2200 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2204 : Span degreeCountOK 2204 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval2176x8 : Span degreeCountOK 2176 8 :=
  span_append (start := 2176) (lenA := 4) (lenB := 4) degreeCheck2176 degreeCheck2180
private theorem degreeInterval2184x8 : Span degreeCountOK 2184 8 :=
  span_append (start := 2184) (lenA := 4) (lenB := 4) degreeCheck2184 degreeCheck2188
private theorem degreeInterval2192x8 : Span degreeCountOK 2192 8 :=
  span_append (start := 2192) (lenA := 4) (lenB := 4) degreeCheck2192 degreeCheck2196
private theorem degreeInterval2200x8 : Span degreeCountOK 2200 8 :=
  span_append (start := 2200) (lenA := 4) (lenB := 4) degreeCheck2200 degreeCheck2204
private theorem degreeInterval2176x16 : Span degreeCountOK 2176 16 :=
  span_append (start := 2176) (lenA := 8) (lenB := 8) degreeInterval2176x8 degreeInterval2184x8
private theorem degreeInterval2192x16 : Span degreeCountOK 2192 16 :=
  span_append (start := 2192) (lenA := 8) (lenB := 8) degreeInterval2192x8 degreeInterval2200x8
private theorem degreeInterval2176x32 : Span degreeCountOK 2176 32 :=
  span_append (start := 2176) (lenA := 16) (lenB := 16) degreeInterval2176x16 degreeInterval2192x16
theorem degreeBlock2176 : Span degreeCountOK 2176 32 := degreeInterval2176x32
end BinaryDeletion.Frozen.BD01
