import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck704 : Span degreeCountOK 704 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck708 : Span degreeCountOK 708 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck712 : Span degreeCountOK 712 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck716 : Span degreeCountOK 716 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck720 : Span degreeCountOK 720 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck724 : Span degreeCountOK 724 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck728 : Span degreeCountOK 728 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck732 : Span degreeCountOK 732 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval704x8 : Span degreeCountOK 704 8 :=
  span_append (start := 704) (lenA := 4) (lenB := 4) degreeCheck704 degreeCheck708
private theorem degreeInterval712x8 : Span degreeCountOK 712 8 :=
  span_append (start := 712) (lenA := 4) (lenB := 4) degreeCheck712 degreeCheck716
private theorem degreeInterval720x8 : Span degreeCountOK 720 8 :=
  span_append (start := 720) (lenA := 4) (lenB := 4) degreeCheck720 degreeCheck724
private theorem degreeInterval728x8 : Span degreeCountOK 728 8 :=
  span_append (start := 728) (lenA := 4) (lenB := 4) degreeCheck728 degreeCheck732
private theorem degreeInterval704x16 : Span degreeCountOK 704 16 :=
  span_append (start := 704) (lenA := 8) (lenB := 8) degreeInterval704x8 degreeInterval712x8
private theorem degreeInterval720x16 : Span degreeCountOK 720 16 :=
  span_append (start := 720) (lenA := 8) (lenB := 8) degreeInterval720x8 degreeInterval728x8
private theorem degreeInterval704x32 : Span degreeCountOK 704 32 :=
  span_append (start := 704) (lenA := 16) (lenB := 16) degreeInterval704x16 degreeInterval720x16
theorem degreeBlock704 : Span degreeCountOK 704 32 := degreeInterval704x32
end BinaryDeletion.Frozen.BD01
