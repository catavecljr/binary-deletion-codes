import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck768 : Span degreeCountOK 768 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck772 : Span degreeCountOK 772 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck776 : Span degreeCountOK 776 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck780 : Span degreeCountOK 780 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck784 : Span degreeCountOK 784 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck788 : Span degreeCountOK 788 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck792 : Span degreeCountOK 792 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck796 : Span degreeCountOK 796 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval768x8 : Span degreeCountOK 768 8 :=
  span_append (start := 768) (lenA := 4) (lenB := 4) degreeCheck768 degreeCheck772
private theorem degreeInterval776x8 : Span degreeCountOK 776 8 :=
  span_append (start := 776) (lenA := 4) (lenB := 4) degreeCheck776 degreeCheck780
private theorem degreeInterval784x8 : Span degreeCountOK 784 8 :=
  span_append (start := 784) (lenA := 4) (lenB := 4) degreeCheck784 degreeCheck788
private theorem degreeInterval792x8 : Span degreeCountOK 792 8 :=
  span_append (start := 792) (lenA := 4) (lenB := 4) degreeCheck792 degreeCheck796
private theorem degreeInterval768x16 : Span degreeCountOK 768 16 :=
  span_append (start := 768) (lenA := 8) (lenB := 8) degreeInterval768x8 degreeInterval776x8
private theorem degreeInterval784x16 : Span degreeCountOK 784 16 :=
  span_append (start := 784) (lenA := 8) (lenB := 8) degreeInterval784x8 degreeInterval792x8
private theorem degreeInterval768x32 : Span degreeCountOK 768 32 :=
  span_append (start := 768) (lenA := 16) (lenB := 16) degreeInterval768x16 degreeInterval784x16
theorem degreeBlock768 : Span degreeCountOK 768 32 := degreeInterval768x32
end BinaryDeletion.Frozen.BD01
