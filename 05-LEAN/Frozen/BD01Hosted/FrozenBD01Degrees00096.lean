import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck96 : Span degreeCountOK 96 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck100 : Span degreeCountOK 100 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck104 : Span degreeCountOK 104 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck108 : Span degreeCountOK 108 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck112 : Span degreeCountOK 112 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck116 : Span degreeCountOK 116 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck120 : Span degreeCountOK 120 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck124 : Span degreeCountOK 124 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval96x8 : Span degreeCountOK 96 8 :=
  span_append (start := 96) (lenA := 4) (lenB := 4) degreeCheck96 degreeCheck100
private theorem degreeInterval104x8 : Span degreeCountOK 104 8 :=
  span_append (start := 104) (lenA := 4) (lenB := 4) degreeCheck104 degreeCheck108
private theorem degreeInterval112x8 : Span degreeCountOK 112 8 :=
  span_append (start := 112) (lenA := 4) (lenB := 4) degreeCheck112 degreeCheck116
private theorem degreeInterval120x8 : Span degreeCountOK 120 8 :=
  span_append (start := 120) (lenA := 4) (lenB := 4) degreeCheck120 degreeCheck124
private theorem degreeInterval96x16 : Span degreeCountOK 96 16 :=
  span_append (start := 96) (lenA := 8) (lenB := 8) degreeInterval96x8 degreeInterval104x8
private theorem degreeInterval112x16 : Span degreeCountOK 112 16 :=
  span_append (start := 112) (lenA := 8) (lenB := 8) degreeInterval112x8 degreeInterval120x8
private theorem degreeInterval96x32 : Span degreeCountOK 96 32 :=
  span_append (start := 96) (lenA := 16) (lenB := 16) degreeInterval96x16 degreeInterval112x16
theorem degreeBlock96 : Span degreeCountOK 96 32 := degreeInterval96x32
end BinaryDeletion.Frozen.BD01
