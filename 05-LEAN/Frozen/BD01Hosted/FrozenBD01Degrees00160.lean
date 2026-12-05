import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck160 : Span degreeCountOK 160 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck164 : Span degreeCountOK 164 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck168 : Span degreeCountOK 168 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck172 : Span degreeCountOK 172 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck176 : Span degreeCountOK 176 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck180 : Span degreeCountOK 180 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck184 : Span degreeCountOK 184 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck188 : Span degreeCountOK 188 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval160x8 : Span degreeCountOK 160 8 :=
  span_append (start := 160) (lenA := 4) (lenB := 4) degreeCheck160 degreeCheck164
private theorem degreeInterval168x8 : Span degreeCountOK 168 8 :=
  span_append (start := 168) (lenA := 4) (lenB := 4) degreeCheck168 degreeCheck172
private theorem degreeInterval176x8 : Span degreeCountOK 176 8 :=
  span_append (start := 176) (lenA := 4) (lenB := 4) degreeCheck176 degreeCheck180
private theorem degreeInterval184x8 : Span degreeCountOK 184 8 :=
  span_append (start := 184) (lenA := 4) (lenB := 4) degreeCheck184 degreeCheck188
private theorem degreeInterval160x16 : Span degreeCountOK 160 16 :=
  span_append (start := 160) (lenA := 8) (lenB := 8) degreeInterval160x8 degreeInterval168x8
private theorem degreeInterval176x16 : Span degreeCountOK 176 16 :=
  span_append (start := 176) (lenA := 8) (lenB := 8) degreeInterval176x8 degreeInterval184x8
private theorem degreeInterval160x32 : Span degreeCountOK 160 32 :=
  span_append (start := 160) (lenA := 16) (lenB := 16) degreeInterval160x16 degreeInterval176x16
theorem degreeBlock160 : Span degreeCountOK 160 32 := degreeInterval160x32
end BinaryDeletion.Frozen.BD01
