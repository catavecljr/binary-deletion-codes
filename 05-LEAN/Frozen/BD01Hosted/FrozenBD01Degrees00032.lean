import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck32 : Span degreeCountOK 32 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck36 : Span degreeCountOK 36 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck40 : Span degreeCountOK 40 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck44 : Span degreeCountOK 44 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck48 : Span degreeCountOK 48 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck52 : Span degreeCountOK 52 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck56 : Span degreeCountOK 56 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck60 : Span degreeCountOK 60 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval32x8 : Span degreeCountOK 32 8 :=
  span_append (start := 32) (lenA := 4) (lenB := 4) degreeCheck32 degreeCheck36
private theorem degreeInterval40x8 : Span degreeCountOK 40 8 :=
  span_append (start := 40) (lenA := 4) (lenB := 4) degreeCheck40 degreeCheck44
private theorem degreeInterval48x8 : Span degreeCountOK 48 8 :=
  span_append (start := 48) (lenA := 4) (lenB := 4) degreeCheck48 degreeCheck52
private theorem degreeInterval56x8 : Span degreeCountOK 56 8 :=
  span_append (start := 56) (lenA := 4) (lenB := 4) degreeCheck56 degreeCheck60
private theorem degreeInterval32x16 : Span degreeCountOK 32 16 :=
  span_append (start := 32) (lenA := 8) (lenB := 8) degreeInterval32x8 degreeInterval40x8
private theorem degreeInterval48x16 : Span degreeCountOK 48 16 :=
  span_append (start := 48) (lenA := 8) (lenB := 8) degreeInterval48x8 degreeInterval56x8
private theorem degreeInterval32x32 : Span degreeCountOK 32 32 :=
  span_append (start := 32) (lenA := 16) (lenB := 16) degreeInterval32x16 degreeInterval48x16
theorem degreeBlock32 : Span degreeCountOK 32 32 := degreeInterval32x32
end BinaryDeletion.Frozen.BD01
