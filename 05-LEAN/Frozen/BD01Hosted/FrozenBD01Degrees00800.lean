import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck800 : Span degreeCountOK 800 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck804 : Span degreeCountOK 804 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck808 : Span degreeCountOK 808 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck812 : Span degreeCountOK 812 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck816 : Span degreeCountOK 816 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck820 : Span degreeCountOK 820 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck824 : Span degreeCountOK 824 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck828 : Span degreeCountOK 828 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval800x8 : Span degreeCountOK 800 8 :=
  span_append (start := 800) (lenA := 4) (lenB := 4) degreeCheck800 degreeCheck804
private theorem degreeInterval808x8 : Span degreeCountOK 808 8 :=
  span_append (start := 808) (lenA := 4) (lenB := 4) degreeCheck808 degreeCheck812
private theorem degreeInterval816x8 : Span degreeCountOK 816 8 :=
  span_append (start := 816) (lenA := 4) (lenB := 4) degreeCheck816 degreeCheck820
private theorem degreeInterval824x8 : Span degreeCountOK 824 8 :=
  span_append (start := 824) (lenA := 4) (lenB := 4) degreeCheck824 degreeCheck828
private theorem degreeInterval800x16 : Span degreeCountOK 800 16 :=
  span_append (start := 800) (lenA := 8) (lenB := 8) degreeInterval800x8 degreeInterval808x8
private theorem degreeInterval816x16 : Span degreeCountOK 816 16 :=
  span_append (start := 816) (lenA := 8) (lenB := 8) degreeInterval816x8 degreeInterval824x8
private theorem degreeInterval800x32 : Span degreeCountOK 800 32 :=
  span_append (start := 800) (lenA := 16) (lenB := 16) degreeInterval800x16 degreeInterval816x16
theorem degreeBlock800 : Span degreeCountOK 800 32 := degreeInterval800x32
end BinaryDeletion.Frozen.BD01
