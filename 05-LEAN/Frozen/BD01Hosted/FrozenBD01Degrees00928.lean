import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck928 : Span degreeCountOK 928 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck932 : Span degreeCountOK 932 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck936 : Span degreeCountOK 936 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck940 : Span degreeCountOK 940 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck944 : Span degreeCountOK 944 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck948 : Span degreeCountOK 948 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck952 : Span degreeCountOK 952 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck956 : Span degreeCountOK 956 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval928x8 : Span degreeCountOK 928 8 :=
  span_append (start := 928) (lenA := 4) (lenB := 4) degreeCheck928 degreeCheck932
private theorem degreeInterval936x8 : Span degreeCountOK 936 8 :=
  span_append (start := 936) (lenA := 4) (lenB := 4) degreeCheck936 degreeCheck940
private theorem degreeInterval944x8 : Span degreeCountOK 944 8 :=
  span_append (start := 944) (lenA := 4) (lenB := 4) degreeCheck944 degreeCheck948
private theorem degreeInterval952x8 : Span degreeCountOK 952 8 :=
  span_append (start := 952) (lenA := 4) (lenB := 4) degreeCheck952 degreeCheck956
private theorem degreeInterval928x16 : Span degreeCountOK 928 16 :=
  span_append (start := 928) (lenA := 8) (lenB := 8) degreeInterval928x8 degreeInterval936x8
private theorem degreeInterval944x16 : Span degreeCountOK 944 16 :=
  span_append (start := 944) (lenA := 8) (lenB := 8) degreeInterval944x8 degreeInterval952x8
private theorem degreeInterval928x32 : Span degreeCountOK 928 32 :=
  span_append (start := 928) (lenA := 16) (lenB := 16) degreeInterval928x16 degreeInterval944x16
theorem degreeBlock928 : Span degreeCountOK 928 32 := degreeInterval928x32
end BinaryDeletion.Frozen.BD01
