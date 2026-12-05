import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck1440 : Span degreeCountOK 1440 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1444 : Span degreeCountOK 1444 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1448 : Span degreeCountOK 1448 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1452 : Span degreeCountOK 1452 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1456 : Span degreeCountOK 1456 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1460 : Span degreeCountOK 1460 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1464 : Span degreeCountOK 1464 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1468 : Span degreeCountOK 1468 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval1440x8 : Span degreeCountOK 1440 8 :=
  span_append (start := 1440) (lenA := 4) (lenB := 4) degreeCheck1440 degreeCheck1444
private theorem degreeInterval1448x8 : Span degreeCountOK 1448 8 :=
  span_append (start := 1448) (lenA := 4) (lenB := 4) degreeCheck1448 degreeCheck1452
private theorem degreeInterval1456x8 : Span degreeCountOK 1456 8 :=
  span_append (start := 1456) (lenA := 4) (lenB := 4) degreeCheck1456 degreeCheck1460
private theorem degreeInterval1464x8 : Span degreeCountOK 1464 8 :=
  span_append (start := 1464) (lenA := 4) (lenB := 4) degreeCheck1464 degreeCheck1468
private theorem degreeInterval1440x16 : Span degreeCountOK 1440 16 :=
  span_append (start := 1440) (lenA := 8) (lenB := 8) degreeInterval1440x8 degreeInterval1448x8
private theorem degreeInterval1456x16 : Span degreeCountOK 1456 16 :=
  span_append (start := 1456) (lenA := 8) (lenB := 8) degreeInterval1456x8 degreeInterval1464x8
private theorem degreeInterval1440x32 : Span degreeCountOK 1440 32 :=
  span_append (start := 1440) (lenA := 16) (lenB := 16) degreeInterval1440x16 degreeInterval1456x16
theorem degreeBlock1440 : Span degreeCountOK 1440 32 := degreeInterval1440x32
end BinaryDeletion.Frozen.BD01
