import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck3296 : Span degreeCountOK 3296 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3300 : Span degreeCountOK 3300 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3304 : Span degreeCountOK 3304 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3308 : Span degreeCountOK 3308 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3312 : Span degreeCountOK 3312 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3316 : Span degreeCountOK 3316 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3320 : Span degreeCountOK 3320 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3324 : Span degreeCountOK 3324 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval3296x8 : Span degreeCountOK 3296 8 :=
  span_append (start := 3296) (lenA := 4) (lenB := 4) degreeCheck3296 degreeCheck3300
private theorem degreeInterval3304x8 : Span degreeCountOK 3304 8 :=
  span_append (start := 3304) (lenA := 4) (lenB := 4) degreeCheck3304 degreeCheck3308
private theorem degreeInterval3312x8 : Span degreeCountOK 3312 8 :=
  span_append (start := 3312) (lenA := 4) (lenB := 4) degreeCheck3312 degreeCheck3316
private theorem degreeInterval3320x8 : Span degreeCountOK 3320 8 :=
  span_append (start := 3320) (lenA := 4) (lenB := 4) degreeCheck3320 degreeCheck3324
private theorem degreeInterval3296x16 : Span degreeCountOK 3296 16 :=
  span_append (start := 3296) (lenA := 8) (lenB := 8) degreeInterval3296x8 degreeInterval3304x8
private theorem degreeInterval3312x16 : Span degreeCountOK 3312 16 :=
  span_append (start := 3312) (lenA := 8) (lenB := 8) degreeInterval3312x8 degreeInterval3320x8
private theorem degreeInterval3296x32 : Span degreeCountOK 3296 32 :=
  span_append (start := 3296) (lenA := 16) (lenB := 16) degreeInterval3296x16 degreeInterval3312x16
theorem degreeBlock3296 : Span degreeCountOK 3296 32 := degreeInterval3296x32
end BinaryDeletion.Frozen.BD01
