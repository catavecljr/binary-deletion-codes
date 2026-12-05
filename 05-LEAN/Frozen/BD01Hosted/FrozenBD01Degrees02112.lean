import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck2112 : Span degreeCountOK 2112 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2116 : Span degreeCountOK 2116 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2120 : Span degreeCountOK 2120 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2124 : Span degreeCountOK 2124 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2128 : Span degreeCountOK 2128 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2132 : Span degreeCountOK 2132 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2136 : Span degreeCountOK 2136 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2140 : Span degreeCountOK 2140 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval2112x8 : Span degreeCountOK 2112 8 :=
  span_append (start := 2112) (lenA := 4) (lenB := 4) degreeCheck2112 degreeCheck2116
private theorem degreeInterval2120x8 : Span degreeCountOK 2120 8 :=
  span_append (start := 2120) (lenA := 4) (lenB := 4) degreeCheck2120 degreeCheck2124
private theorem degreeInterval2128x8 : Span degreeCountOK 2128 8 :=
  span_append (start := 2128) (lenA := 4) (lenB := 4) degreeCheck2128 degreeCheck2132
private theorem degreeInterval2136x8 : Span degreeCountOK 2136 8 :=
  span_append (start := 2136) (lenA := 4) (lenB := 4) degreeCheck2136 degreeCheck2140
private theorem degreeInterval2112x16 : Span degreeCountOK 2112 16 :=
  span_append (start := 2112) (lenA := 8) (lenB := 8) degreeInterval2112x8 degreeInterval2120x8
private theorem degreeInterval2128x16 : Span degreeCountOK 2128 16 :=
  span_append (start := 2128) (lenA := 8) (lenB := 8) degreeInterval2128x8 degreeInterval2136x8
private theorem degreeInterval2112x32 : Span degreeCountOK 2112 32 :=
  span_append (start := 2112) (lenA := 16) (lenB := 16) degreeInterval2112x16 degreeInterval2128x16
theorem degreeBlock2112 : Span degreeCountOK 2112 32 := degreeInterval2112x32
end BinaryDeletion.Frozen.BD01
