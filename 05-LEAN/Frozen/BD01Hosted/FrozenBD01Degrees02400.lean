import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck2400 : Span degreeCountOK 2400 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2404 : Span degreeCountOK 2404 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2408 : Span degreeCountOK 2408 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2412 : Span degreeCountOK 2412 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2416 : Span degreeCountOK 2416 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2420 : Span degreeCountOK 2420 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2424 : Span degreeCountOK 2424 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2428 : Span degreeCountOK 2428 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval2400x8 : Span degreeCountOK 2400 8 :=
  span_append (start := 2400) (lenA := 4) (lenB := 4) degreeCheck2400 degreeCheck2404
private theorem degreeInterval2408x8 : Span degreeCountOK 2408 8 :=
  span_append (start := 2408) (lenA := 4) (lenB := 4) degreeCheck2408 degreeCheck2412
private theorem degreeInterval2416x8 : Span degreeCountOK 2416 8 :=
  span_append (start := 2416) (lenA := 4) (lenB := 4) degreeCheck2416 degreeCheck2420
private theorem degreeInterval2424x8 : Span degreeCountOK 2424 8 :=
  span_append (start := 2424) (lenA := 4) (lenB := 4) degreeCheck2424 degreeCheck2428
private theorem degreeInterval2400x16 : Span degreeCountOK 2400 16 :=
  span_append (start := 2400) (lenA := 8) (lenB := 8) degreeInterval2400x8 degreeInterval2408x8
private theorem degreeInterval2416x16 : Span degreeCountOK 2416 16 :=
  span_append (start := 2416) (lenA := 8) (lenB := 8) degreeInterval2416x8 degreeInterval2424x8
private theorem degreeInterval2400x32 : Span degreeCountOK 2400 32 :=
  span_append (start := 2400) (lenA := 16) (lenB := 16) degreeInterval2400x16 degreeInterval2416x16
theorem degreeBlock2400 : Span degreeCountOK 2400 32 := degreeInterval2400x32
end BinaryDeletion.Frozen.BD01
