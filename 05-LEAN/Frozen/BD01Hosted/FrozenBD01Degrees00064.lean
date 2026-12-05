import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck64 : Span degreeCountOK 64 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck68 : Span degreeCountOK 68 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck72 : Span degreeCountOK 72 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck76 : Span degreeCountOK 76 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck80 : Span degreeCountOK 80 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck84 : Span degreeCountOK 84 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck88 : Span degreeCountOK 88 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck92 : Span degreeCountOK 92 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval64x8 : Span degreeCountOK 64 8 :=
  span_append (start := 64) (lenA := 4) (lenB := 4) degreeCheck64 degreeCheck68
private theorem degreeInterval72x8 : Span degreeCountOK 72 8 :=
  span_append (start := 72) (lenA := 4) (lenB := 4) degreeCheck72 degreeCheck76
private theorem degreeInterval80x8 : Span degreeCountOK 80 8 :=
  span_append (start := 80) (lenA := 4) (lenB := 4) degreeCheck80 degreeCheck84
private theorem degreeInterval88x8 : Span degreeCountOK 88 8 :=
  span_append (start := 88) (lenA := 4) (lenB := 4) degreeCheck88 degreeCheck92
private theorem degreeInterval64x16 : Span degreeCountOK 64 16 :=
  span_append (start := 64) (lenA := 8) (lenB := 8) degreeInterval64x8 degreeInterval72x8
private theorem degreeInterval80x16 : Span degreeCountOK 80 16 :=
  span_append (start := 80) (lenA := 8) (lenB := 8) degreeInterval80x8 degreeInterval88x8
private theorem degreeInterval64x32 : Span degreeCountOK 64 32 :=
  span_append (start := 64) (lenA := 16) (lenB := 16) degreeInterval64x16 degreeInterval80x16
theorem degreeBlock64 : Span degreeCountOK 64 32 := degreeInterval64x32
end BinaryDeletion.Frozen.BD01
