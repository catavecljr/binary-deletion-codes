import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck2336 : Span degreeCountOK 2336 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2340 : Span degreeCountOK 2340 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2344 : Span degreeCountOK 2344 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2348 : Span degreeCountOK 2348 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2352 : Span degreeCountOK 2352 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2356 : Span degreeCountOK 2356 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2360 : Span degreeCountOK 2360 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2364 : Span degreeCountOK 2364 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval2336x8 : Span degreeCountOK 2336 8 :=
  span_append (start := 2336) (lenA := 4) (lenB := 4) degreeCheck2336 degreeCheck2340
private theorem degreeInterval2344x8 : Span degreeCountOK 2344 8 :=
  span_append (start := 2344) (lenA := 4) (lenB := 4) degreeCheck2344 degreeCheck2348
private theorem degreeInterval2352x8 : Span degreeCountOK 2352 8 :=
  span_append (start := 2352) (lenA := 4) (lenB := 4) degreeCheck2352 degreeCheck2356
private theorem degreeInterval2360x8 : Span degreeCountOK 2360 8 :=
  span_append (start := 2360) (lenA := 4) (lenB := 4) degreeCheck2360 degreeCheck2364
private theorem degreeInterval2336x16 : Span degreeCountOK 2336 16 :=
  span_append (start := 2336) (lenA := 8) (lenB := 8) degreeInterval2336x8 degreeInterval2344x8
private theorem degreeInterval2352x16 : Span degreeCountOK 2352 16 :=
  span_append (start := 2352) (lenA := 8) (lenB := 8) degreeInterval2352x8 degreeInterval2360x8
private theorem degreeInterval2336x32 : Span degreeCountOK 2336 32 :=
  span_append (start := 2336) (lenA := 16) (lenB := 16) degreeInterval2336x16 degreeInterval2352x16
theorem degreeBlock2336 : Span degreeCountOK 2336 32 := degreeInterval2336x32
end BinaryDeletion.Frozen.BD01
