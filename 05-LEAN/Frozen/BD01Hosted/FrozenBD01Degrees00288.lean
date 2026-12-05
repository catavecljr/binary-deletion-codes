import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck288 : Span degreeCountOK 288 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck292 : Span degreeCountOK 292 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck296 : Span degreeCountOK 296 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck300 : Span degreeCountOK 300 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck304 : Span degreeCountOK 304 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck308 : Span degreeCountOK 308 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck312 : Span degreeCountOK 312 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck316 : Span degreeCountOK 316 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval288x8 : Span degreeCountOK 288 8 :=
  span_append (start := 288) (lenA := 4) (lenB := 4) degreeCheck288 degreeCheck292
private theorem degreeInterval296x8 : Span degreeCountOK 296 8 :=
  span_append (start := 296) (lenA := 4) (lenB := 4) degreeCheck296 degreeCheck300
private theorem degreeInterval304x8 : Span degreeCountOK 304 8 :=
  span_append (start := 304) (lenA := 4) (lenB := 4) degreeCheck304 degreeCheck308
private theorem degreeInterval312x8 : Span degreeCountOK 312 8 :=
  span_append (start := 312) (lenA := 4) (lenB := 4) degreeCheck312 degreeCheck316
private theorem degreeInterval288x16 : Span degreeCountOK 288 16 :=
  span_append (start := 288) (lenA := 8) (lenB := 8) degreeInterval288x8 degreeInterval296x8
private theorem degreeInterval304x16 : Span degreeCountOK 304 16 :=
  span_append (start := 304) (lenA := 8) (lenB := 8) degreeInterval304x8 degreeInterval312x8
private theorem degreeInterval288x32 : Span degreeCountOK 288 32 :=
  span_append (start := 288) (lenA := 16) (lenB := 16) degreeInterval288x16 degreeInterval304x16
theorem degreeBlock288 : Span degreeCountOK 288 32 := degreeInterval288x32
end BinaryDeletion.Frozen.BD01
