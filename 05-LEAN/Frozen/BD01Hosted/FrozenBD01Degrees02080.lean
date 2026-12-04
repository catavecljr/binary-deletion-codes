import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck2080 : Span degreeCountOK 2080 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2084 : Span degreeCountOK 2084 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2088 : Span degreeCountOK 2088 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2092 : Span degreeCountOK 2092 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2096 : Span degreeCountOK 2096 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2100 : Span degreeCountOK 2100 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2104 : Span degreeCountOK 2104 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2108 : Span degreeCountOK 2108 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval2080x8 : Span degreeCountOK 2080 8 :=
  span_append (start := 2080) (lenA := 4) (lenB := 4) degreeCheck2080 degreeCheck2084
private theorem degreeInterval2088x8 : Span degreeCountOK 2088 8 :=
  span_append (start := 2088) (lenA := 4) (lenB := 4) degreeCheck2088 degreeCheck2092
private theorem degreeInterval2096x8 : Span degreeCountOK 2096 8 :=
  span_append (start := 2096) (lenA := 4) (lenB := 4) degreeCheck2096 degreeCheck2100
private theorem degreeInterval2104x8 : Span degreeCountOK 2104 8 :=
  span_append (start := 2104) (lenA := 4) (lenB := 4) degreeCheck2104 degreeCheck2108
private theorem degreeInterval2080x16 : Span degreeCountOK 2080 16 :=
  span_append (start := 2080) (lenA := 8) (lenB := 8) degreeInterval2080x8 degreeInterval2088x8
private theorem degreeInterval2096x16 : Span degreeCountOK 2096 16 :=
  span_append (start := 2096) (lenA := 8) (lenB := 8) degreeInterval2096x8 degreeInterval2104x8
private theorem degreeInterval2080x32 : Span degreeCountOK 2080 32 :=
  span_append (start := 2080) (lenA := 16) (lenB := 16) degreeInterval2080x16 degreeInterval2096x16
theorem degreeBlock2080 : Span degreeCountOK 2080 32 := degreeInterval2080x32
end BinaryDeletion.Frozen.BD01
