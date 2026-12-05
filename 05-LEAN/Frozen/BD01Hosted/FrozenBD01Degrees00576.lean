import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck576 : Span degreeCountOK 576 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck580 : Span degreeCountOK 580 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck584 : Span degreeCountOK 584 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck588 : Span degreeCountOK 588 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck592 : Span degreeCountOK 592 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck596 : Span degreeCountOK 596 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck600 : Span degreeCountOK 600 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck604 : Span degreeCountOK 604 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval576x8 : Span degreeCountOK 576 8 :=
  span_append (start := 576) (lenA := 4) (lenB := 4) degreeCheck576 degreeCheck580
private theorem degreeInterval584x8 : Span degreeCountOK 584 8 :=
  span_append (start := 584) (lenA := 4) (lenB := 4) degreeCheck584 degreeCheck588
private theorem degreeInterval592x8 : Span degreeCountOK 592 8 :=
  span_append (start := 592) (lenA := 4) (lenB := 4) degreeCheck592 degreeCheck596
private theorem degreeInterval600x8 : Span degreeCountOK 600 8 :=
  span_append (start := 600) (lenA := 4) (lenB := 4) degreeCheck600 degreeCheck604
private theorem degreeInterval576x16 : Span degreeCountOK 576 16 :=
  span_append (start := 576) (lenA := 8) (lenB := 8) degreeInterval576x8 degreeInterval584x8
private theorem degreeInterval592x16 : Span degreeCountOK 592 16 :=
  span_append (start := 592) (lenA := 8) (lenB := 8) degreeInterval592x8 degreeInterval600x8
private theorem degreeInterval576x32 : Span degreeCountOK 576 32 :=
  span_append (start := 576) (lenA := 16) (lenB := 16) degreeInterval576x16 degreeInterval592x16
theorem degreeBlock576 : Span degreeCountOK 576 32 := degreeInterval576x32
end BinaryDeletion.Frozen.BD01
