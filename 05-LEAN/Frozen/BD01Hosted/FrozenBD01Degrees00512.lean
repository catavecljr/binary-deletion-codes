import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck512 : Span degreeCountOK 512 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck516 : Span degreeCountOK 516 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck520 : Span degreeCountOK 520 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck524 : Span degreeCountOK 524 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck528 : Span degreeCountOK 528 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck532 : Span degreeCountOK 532 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck536 : Span degreeCountOK 536 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck540 : Span degreeCountOK 540 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval512x8 : Span degreeCountOK 512 8 :=
  span_append (start := 512) (lenA := 4) (lenB := 4) degreeCheck512 degreeCheck516
private theorem degreeInterval520x8 : Span degreeCountOK 520 8 :=
  span_append (start := 520) (lenA := 4) (lenB := 4) degreeCheck520 degreeCheck524
private theorem degreeInterval528x8 : Span degreeCountOK 528 8 :=
  span_append (start := 528) (lenA := 4) (lenB := 4) degreeCheck528 degreeCheck532
private theorem degreeInterval536x8 : Span degreeCountOK 536 8 :=
  span_append (start := 536) (lenA := 4) (lenB := 4) degreeCheck536 degreeCheck540
private theorem degreeInterval512x16 : Span degreeCountOK 512 16 :=
  span_append (start := 512) (lenA := 8) (lenB := 8) degreeInterval512x8 degreeInterval520x8
private theorem degreeInterval528x16 : Span degreeCountOK 528 16 :=
  span_append (start := 528) (lenA := 8) (lenB := 8) degreeInterval528x8 degreeInterval536x8
private theorem degreeInterval512x32 : Span degreeCountOK 512 32 :=
  span_append (start := 512) (lenA := 16) (lenB := 16) degreeInterval512x16 degreeInterval528x16
theorem degreeBlock512 : Span degreeCountOK 512 32 := degreeInterval512x32
end BinaryDeletion.Frozen.BD01
