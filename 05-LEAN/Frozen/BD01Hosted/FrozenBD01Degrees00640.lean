import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck640 : Span degreeCountOK 640 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck644 : Span degreeCountOK 644 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck648 : Span degreeCountOK 648 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck652 : Span degreeCountOK 652 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck656 : Span degreeCountOK 656 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck660 : Span degreeCountOK 660 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck664 : Span degreeCountOK 664 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck668 : Span degreeCountOK 668 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval640x8 : Span degreeCountOK 640 8 :=
  span_append (start := 640) (lenA := 4) (lenB := 4) degreeCheck640 degreeCheck644
private theorem degreeInterval648x8 : Span degreeCountOK 648 8 :=
  span_append (start := 648) (lenA := 4) (lenB := 4) degreeCheck648 degreeCheck652
private theorem degreeInterval656x8 : Span degreeCountOK 656 8 :=
  span_append (start := 656) (lenA := 4) (lenB := 4) degreeCheck656 degreeCheck660
private theorem degreeInterval664x8 : Span degreeCountOK 664 8 :=
  span_append (start := 664) (lenA := 4) (lenB := 4) degreeCheck664 degreeCheck668
private theorem degreeInterval640x16 : Span degreeCountOK 640 16 :=
  span_append (start := 640) (lenA := 8) (lenB := 8) degreeInterval640x8 degreeInterval648x8
private theorem degreeInterval656x16 : Span degreeCountOK 656 16 :=
  span_append (start := 656) (lenA := 8) (lenB := 8) degreeInterval656x8 degreeInterval664x8
private theorem degreeInterval640x32 : Span degreeCountOK 640 32 :=
  span_append (start := 640) (lenA := 16) (lenB := 16) degreeInterval640x16 degreeInterval656x16
theorem degreeBlock640 : Span degreeCountOK 640 32 := degreeInterval640x32
end BinaryDeletion.Frozen.BD01
