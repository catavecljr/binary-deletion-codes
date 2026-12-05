import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck2016 : Span degreeCountOK 2016 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2020 : Span degreeCountOK 2020 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2024 : Span degreeCountOK 2024 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2028 : Span degreeCountOK 2028 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2032 : Span degreeCountOK 2032 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2036 : Span degreeCountOK 2036 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2040 : Span degreeCountOK 2040 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2044 : Span degreeCountOK 2044 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval2016x8 : Span degreeCountOK 2016 8 :=
  span_append (start := 2016) (lenA := 4) (lenB := 4) degreeCheck2016 degreeCheck2020
private theorem degreeInterval2024x8 : Span degreeCountOK 2024 8 :=
  span_append (start := 2024) (lenA := 4) (lenB := 4) degreeCheck2024 degreeCheck2028
private theorem degreeInterval2032x8 : Span degreeCountOK 2032 8 :=
  span_append (start := 2032) (lenA := 4) (lenB := 4) degreeCheck2032 degreeCheck2036
private theorem degreeInterval2040x8 : Span degreeCountOK 2040 8 :=
  span_append (start := 2040) (lenA := 4) (lenB := 4) degreeCheck2040 degreeCheck2044
private theorem degreeInterval2016x16 : Span degreeCountOK 2016 16 :=
  span_append (start := 2016) (lenA := 8) (lenB := 8) degreeInterval2016x8 degreeInterval2024x8
private theorem degreeInterval2032x16 : Span degreeCountOK 2032 16 :=
  span_append (start := 2032) (lenA := 8) (lenB := 8) degreeInterval2032x8 degreeInterval2040x8
private theorem degreeInterval2016x32 : Span degreeCountOK 2016 32 :=
  span_append (start := 2016) (lenA := 16) (lenB := 16) degreeInterval2016x16 degreeInterval2032x16
theorem degreeBlock2016 : Span degreeCountOK 2016 32 := degreeInterval2016x32
end BinaryDeletion.Frozen.BD01
