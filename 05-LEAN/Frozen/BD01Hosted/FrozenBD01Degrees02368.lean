import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck2368 : Span degreeCountOK 2368 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2372 : Span degreeCountOK 2372 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2376 : Span degreeCountOK 2376 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2380 : Span degreeCountOK 2380 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2384 : Span degreeCountOK 2384 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2388 : Span degreeCountOK 2388 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2392 : Span degreeCountOK 2392 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2396 : Span degreeCountOK 2396 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval2368x8 : Span degreeCountOK 2368 8 :=
  span_append (start := 2368) (lenA := 4) (lenB := 4) degreeCheck2368 degreeCheck2372
private theorem degreeInterval2376x8 : Span degreeCountOK 2376 8 :=
  span_append (start := 2376) (lenA := 4) (lenB := 4) degreeCheck2376 degreeCheck2380
private theorem degreeInterval2384x8 : Span degreeCountOK 2384 8 :=
  span_append (start := 2384) (lenA := 4) (lenB := 4) degreeCheck2384 degreeCheck2388
private theorem degreeInterval2392x8 : Span degreeCountOK 2392 8 :=
  span_append (start := 2392) (lenA := 4) (lenB := 4) degreeCheck2392 degreeCheck2396
private theorem degreeInterval2368x16 : Span degreeCountOK 2368 16 :=
  span_append (start := 2368) (lenA := 8) (lenB := 8) degreeInterval2368x8 degreeInterval2376x8
private theorem degreeInterval2384x16 : Span degreeCountOK 2384 16 :=
  span_append (start := 2384) (lenA := 8) (lenB := 8) degreeInterval2384x8 degreeInterval2392x8
private theorem degreeInterval2368x32 : Span degreeCountOK 2368 32 :=
  span_append (start := 2368) (lenA := 16) (lenB := 16) degreeInterval2368x16 degreeInterval2384x16
theorem degreeBlock2368 : Span degreeCountOK 2368 32 := degreeInterval2368x32
end BinaryDeletion.Frozen.BD01
