import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck2048 : Span degreeCountOK 2048 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2052 : Span degreeCountOK 2052 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2056 : Span degreeCountOK 2056 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2060 : Span degreeCountOK 2060 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2064 : Span degreeCountOK 2064 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2068 : Span degreeCountOK 2068 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2072 : Span degreeCountOK 2072 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2076 : Span degreeCountOK 2076 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval2048x8 : Span degreeCountOK 2048 8 :=
  span_append (start := 2048) (lenA := 4) (lenB := 4) degreeCheck2048 degreeCheck2052
private theorem degreeInterval2056x8 : Span degreeCountOK 2056 8 :=
  span_append (start := 2056) (lenA := 4) (lenB := 4) degreeCheck2056 degreeCheck2060
private theorem degreeInterval2064x8 : Span degreeCountOK 2064 8 :=
  span_append (start := 2064) (lenA := 4) (lenB := 4) degreeCheck2064 degreeCheck2068
private theorem degreeInterval2072x8 : Span degreeCountOK 2072 8 :=
  span_append (start := 2072) (lenA := 4) (lenB := 4) degreeCheck2072 degreeCheck2076
private theorem degreeInterval2048x16 : Span degreeCountOK 2048 16 :=
  span_append (start := 2048) (lenA := 8) (lenB := 8) degreeInterval2048x8 degreeInterval2056x8
private theorem degreeInterval2064x16 : Span degreeCountOK 2064 16 :=
  span_append (start := 2064) (lenA := 8) (lenB := 8) degreeInterval2064x8 degreeInterval2072x8
private theorem degreeInterval2048x32 : Span degreeCountOK 2048 32 :=
  span_append (start := 2048) (lenA := 16) (lenB := 16) degreeInterval2048x16 degreeInterval2064x16
theorem degreeBlock2048 : Span degreeCountOK 2048 32 := degreeInterval2048x32
end BinaryDeletion.Frozen.BD01
