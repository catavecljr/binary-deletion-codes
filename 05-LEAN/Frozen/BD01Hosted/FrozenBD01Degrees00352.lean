import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck352 : Span degreeCountOK 352 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck356 : Span degreeCountOK 356 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck360 : Span degreeCountOK 360 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck364 : Span degreeCountOK 364 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck368 : Span degreeCountOK 368 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck372 : Span degreeCountOK 372 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck376 : Span degreeCountOK 376 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck380 : Span degreeCountOK 380 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval352x8 : Span degreeCountOK 352 8 :=
  span_append (start := 352) (lenA := 4) (lenB := 4) degreeCheck352 degreeCheck356
private theorem degreeInterval360x8 : Span degreeCountOK 360 8 :=
  span_append (start := 360) (lenA := 4) (lenB := 4) degreeCheck360 degreeCheck364
private theorem degreeInterval368x8 : Span degreeCountOK 368 8 :=
  span_append (start := 368) (lenA := 4) (lenB := 4) degreeCheck368 degreeCheck372
private theorem degreeInterval376x8 : Span degreeCountOK 376 8 :=
  span_append (start := 376) (lenA := 4) (lenB := 4) degreeCheck376 degreeCheck380
private theorem degreeInterval352x16 : Span degreeCountOK 352 16 :=
  span_append (start := 352) (lenA := 8) (lenB := 8) degreeInterval352x8 degreeInterval360x8
private theorem degreeInterval368x16 : Span degreeCountOK 368 16 :=
  span_append (start := 368) (lenA := 8) (lenB := 8) degreeInterval368x8 degreeInterval376x8
private theorem degreeInterval352x32 : Span degreeCountOK 352 32 :=
  span_append (start := 352) (lenA := 16) (lenB := 16) degreeInterval352x16 degreeInterval368x16
theorem degreeBlock352 : Span degreeCountOK 352 32 := degreeInterval352x32
end BinaryDeletion.Frozen.BD01
