import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck320 : Span degreeCountOK 320 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck324 : Span degreeCountOK 324 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck328 : Span degreeCountOK 328 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck332 : Span degreeCountOK 332 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck336 : Span degreeCountOK 336 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck340 : Span degreeCountOK 340 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck344 : Span degreeCountOK 344 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck348 : Span degreeCountOK 348 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval320x8 : Span degreeCountOK 320 8 :=
  span_append (start := 320) (lenA := 4) (lenB := 4) degreeCheck320 degreeCheck324
private theorem degreeInterval328x8 : Span degreeCountOK 328 8 :=
  span_append (start := 328) (lenA := 4) (lenB := 4) degreeCheck328 degreeCheck332
private theorem degreeInterval336x8 : Span degreeCountOK 336 8 :=
  span_append (start := 336) (lenA := 4) (lenB := 4) degreeCheck336 degreeCheck340
private theorem degreeInterval344x8 : Span degreeCountOK 344 8 :=
  span_append (start := 344) (lenA := 4) (lenB := 4) degreeCheck344 degreeCheck348
private theorem degreeInterval320x16 : Span degreeCountOK 320 16 :=
  span_append (start := 320) (lenA := 8) (lenB := 8) degreeInterval320x8 degreeInterval328x8
private theorem degreeInterval336x16 : Span degreeCountOK 336 16 :=
  span_append (start := 336) (lenA := 8) (lenB := 8) degreeInterval336x8 degreeInterval344x8
private theorem degreeInterval320x32 : Span degreeCountOK 320 32 :=
  span_append (start := 320) (lenA := 16) (lenB := 16) degreeInterval320x16 degreeInterval336x16
theorem degreeBlock320 : Span degreeCountOK 320 32 := degreeInterval320x32
end BinaryDeletion.Frozen.BD01
