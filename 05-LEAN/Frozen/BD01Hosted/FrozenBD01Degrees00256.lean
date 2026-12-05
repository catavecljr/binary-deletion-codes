import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck256 : Span degreeCountOK 256 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck260 : Span degreeCountOK 260 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck264 : Span degreeCountOK 264 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck268 : Span degreeCountOK 268 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck272 : Span degreeCountOK 272 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck276 : Span degreeCountOK 276 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck280 : Span degreeCountOK 280 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck284 : Span degreeCountOK 284 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval256x8 : Span degreeCountOK 256 8 :=
  span_append (start := 256) (lenA := 4) (lenB := 4) degreeCheck256 degreeCheck260
private theorem degreeInterval264x8 : Span degreeCountOK 264 8 :=
  span_append (start := 264) (lenA := 4) (lenB := 4) degreeCheck264 degreeCheck268
private theorem degreeInterval272x8 : Span degreeCountOK 272 8 :=
  span_append (start := 272) (lenA := 4) (lenB := 4) degreeCheck272 degreeCheck276
private theorem degreeInterval280x8 : Span degreeCountOK 280 8 :=
  span_append (start := 280) (lenA := 4) (lenB := 4) degreeCheck280 degreeCheck284
private theorem degreeInterval256x16 : Span degreeCountOK 256 16 :=
  span_append (start := 256) (lenA := 8) (lenB := 8) degreeInterval256x8 degreeInterval264x8
private theorem degreeInterval272x16 : Span degreeCountOK 272 16 :=
  span_append (start := 272) (lenA := 8) (lenB := 8) degreeInterval272x8 degreeInterval280x8
private theorem degreeInterval256x32 : Span degreeCountOK 256 32 :=
  span_append (start := 256) (lenA := 16) (lenB := 16) degreeInterval256x16 degreeInterval272x16
theorem degreeBlock256 : Span degreeCountOK 256 32 := degreeInterval256x32
end BinaryDeletion.Frozen.BD01
