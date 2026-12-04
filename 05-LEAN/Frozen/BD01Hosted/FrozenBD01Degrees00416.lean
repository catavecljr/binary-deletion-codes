import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck416 : Span degreeCountOK 416 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck420 : Span degreeCountOK 420 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck424 : Span degreeCountOK 424 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck428 : Span degreeCountOK 428 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck432 : Span degreeCountOK 432 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck436 : Span degreeCountOK 436 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck440 : Span degreeCountOK 440 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck444 : Span degreeCountOK 444 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval416x8 : Span degreeCountOK 416 8 :=
  span_append (start := 416) (lenA := 4) (lenB := 4) degreeCheck416 degreeCheck420
private theorem degreeInterval424x8 : Span degreeCountOK 424 8 :=
  span_append (start := 424) (lenA := 4) (lenB := 4) degreeCheck424 degreeCheck428
private theorem degreeInterval432x8 : Span degreeCountOK 432 8 :=
  span_append (start := 432) (lenA := 4) (lenB := 4) degreeCheck432 degreeCheck436
private theorem degreeInterval440x8 : Span degreeCountOK 440 8 :=
  span_append (start := 440) (lenA := 4) (lenB := 4) degreeCheck440 degreeCheck444
private theorem degreeInterval416x16 : Span degreeCountOK 416 16 :=
  span_append (start := 416) (lenA := 8) (lenB := 8) degreeInterval416x8 degreeInterval424x8
private theorem degreeInterval432x16 : Span degreeCountOK 432 16 :=
  span_append (start := 432) (lenA := 8) (lenB := 8) degreeInterval432x8 degreeInterval440x8
private theorem degreeInterval416x32 : Span degreeCountOK 416 32 :=
  span_append (start := 416) (lenA := 16) (lenB := 16) degreeInterval416x16 degreeInterval432x16
theorem degreeBlock416 : Span degreeCountOK 416 32 := degreeInterval416x32
end BinaryDeletion.Frozen.BD01
