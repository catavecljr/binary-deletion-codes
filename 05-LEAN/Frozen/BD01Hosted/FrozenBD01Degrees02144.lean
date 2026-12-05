import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck2144 : Span degreeCountOK 2144 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2148 : Span degreeCountOK 2148 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2152 : Span degreeCountOK 2152 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2156 : Span degreeCountOK 2156 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2160 : Span degreeCountOK 2160 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2164 : Span degreeCountOK 2164 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2168 : Span degreeCountOK 2168 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2172 : Span degreeCountOK 2172 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval2144x8 : Span degreeCountOK 2144 8 :=
  span_append (start := 2144) (lenA := 4) (lenB := 4) degreeCheck2144 degreeCheck2148
private theorem degreeInterval2152x8 : Span degreeCountOK 2152 8 :=
  span_append (start := 2152) (lenA := 4) (lenB := 4) degreeCheck2152 degreeCheck2156
private theorem degreeInterval2160x8 : Span degreeCountOK 2160 8 :=
  span_append (start := 2160) (lenA := 4) (lenB := 4) degreeCheck2160 degreeCheck2164
private theorem degreeInterval2168x8 : Span degreeCountOK 2168 8 :=
  span_append (start := 2168) (lenA := 4) (lenB := 4) degreeCheck2168 degreeCheck2172
private theorem degreeInterval2144x16 : Span degreeCountOK 2144 16 :=
  span_append (start := 2144) (lenA := 8) (lenB := 8) degreeInterval2144x8 degreeInterval2152x8
private theorem degreeInterval2160x16 : Span degreeCountOK 2160 16 :=
  span_append (start := 2160) (lenA := 8) (lenB := 8) degreeInterval2160x8 degreeInterval2168x8
private theorem degreeInterval2144x32 : Span degreeCountOK 2144 32 :=
  span_append (start := 2144) (lenA := 16) (lenB := 16) degreeInterval2144x16 degreeInterval2160x16
theorem degreeBlock2144 : Span degreeCountOK 2144 32 := degreeInterval2144x32
end BinaryDeletion.Frozen.BD01
