import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck992 : Span degreeCountOK 992 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck996 : Span degreeCountOK 996 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1000 : Span degreeCountOK 1000 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1004 : Span degreeCountOK 1004 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1008 : Span degreeCountOK 1008 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1012 : Span degreeCountOK 1012 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1016 : Span degreeCountOK 1016 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1020 : Span degreeCountOK 1020 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval992x8 : Span degreeCountOK 992 8 :=
  span_append (start := 992) (lenA := 4) (lenB := 4) degreeCheck992 degreeCheck996
private theorem degreeInterval1000x8 : Span degreeCountOK 1000 8 :=
  span_append (start := 1000) (lenA := 4) (lenB := 4) degreeCheck1000 degreeCheck1004
private theorem degreeInterval1008x8 : Span degreeCountOK 1008 8 :=
  span_append (start := 1008) (lenA := 4) (lenB := 4) degreeCheck1008 degreeCheck1012
private theorem degreeInterval1016x8 : Span degreeCountOK 1016 8 :=
  span_append (start := 1016) (lenA := 4) (lenB := 4) degreeCheck1016 degreeCheck1020
private theorem degreeInterval992x16 : Span degreeCountOK 992 16 :=
  span_append (start := 992) (lenA := 8) (lenB := 8) degreeInterval992x8 degreeInterval1000x8
private theorem degreeInterval1008x16 : Span degreeCountOK 1008 16 :=
  span_append (start := 1008) (lenA := 8) (lenB := 8) degreeInterval1008x8 degreeInterval1016x8
private theorem degreeInterval992x32 : Span degreeCountOK 992 32 :=
  span_append (start := 992) (lenA := 16) (lenB := 16) degreeInterval992x16 degreeInterval1008x16
theorem degreeBlock992 : Span degreeCountOK 992 32 := degreeInterval992x32
end BinaryDeletion.Frozen.BD01
