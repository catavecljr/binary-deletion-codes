import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck128 : Span degreeCountOK 128 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck132 : Span degreeCountOK 132 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck136 : Span degreeCountOK 136 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck140 : Span degreeCountOK 140 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck144 : Span degreeCountOK 144 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck148 : Span degreeCountOK 148 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck152 : Span degreeCountOK 152 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck156 : Span degreeCountOK 156 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval128x8 : Span degreeCountOK 128 8 :=
  span_append (start := 128) (lenA := 4) (lenB := 4) degreeCheck128 degreeCheck132
private theorem degreeInterval136x8 : Span degreeCountOK 136 8 :=
  span_append (start := 136) (lenA := 4) (lenB := 4) degreeCheck136 degreeCheck140
private theorem degreeInterval144x8 : Span degreeCountOK 144 8 :=
  span_append (start := 144) (lenA := 4) (lenB := 4) degreeCheck144 degreeCheck148
private theorem degreeInterval152x8 : Span degreeCountOK 152 8 :=
  span_append (start := 152) (lenA := 4) (lenB := 4) degreeCheck152 degreeCheck156
private theorem degreeInterval128x16 : Span degreeCountOK 128 16 :=
  span_append (start := 128) (lenA := 8) (lenB := 8) degreeInterval128x8 degreeInterval136x8
private theorem degreeInterval144x16 : Span degreeCountOK 144 16 :=
  span_append (start := 144) (lenA := 8) (lenB := 8) degreeInterval144x8 degreeInterval152x8
private theorem degreeInterval128x32 : Span degreeCountOK 128 32 :=
  span_append (start := 128) (lenA := 16) (lenB := 16) degreeInterval128x16 degreeInterval144x16
theorem degreeBlock128 : Span degreeCountOK 128 32 := degreeInterval128x32
end BinaryDeletion.Frozen.BD01
