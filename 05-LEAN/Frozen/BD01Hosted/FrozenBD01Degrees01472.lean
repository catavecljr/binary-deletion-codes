import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck1472 : Span degreeCountOK 1472 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1476 : Span degreeCountOK 1476 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1480 : Span degreeCountOK 1480 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1484 : Span degreeCountOK 1484 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1488 : Span degreeCountOK 1488 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1492 : Span degreeCountOK 1492 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1496 : Span degreeCountOK 1496 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1500 : Span degreeCountOK 1500 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval1472x8 : Span degreeCountOK 1472 8 :=
  span_append (start := 1472) (lenA := 4) (lenB := 4) degreeCheck1472 degreeCheck1476
private theorem degreeInterval1480x8 : Span degreeCountOK 1480 8 :=
  span_append (start := 1480) (lenA := 4) (lenB := 4) degreeCheck1480 degreeCheck1484
private theorem degreeInterval1488x8 : Span degreeCountOK 1488 8 :=
  span_append (start := 1488) (lenA := 4) (lenB := 4) degreeCheck1488 degreeCheck1492
private theorem degreeInterval1496x8 : Span degreeCountOK 1496 8 :=
  span_append (start := 1496) (lenA := 4) (lenB := 4) degreeCheck1496 degreeCheck1500
private theorem degreeInterval1472x16 : Span degreeCountOK 1472 16 :=
  span_append (start := 1472) (lenA := 8) (lenB := 8) degreeInterval1472x8 degreeInterval1480x8
private theorem degreeInterval1488x16 : Span degreeCountOK 1488 16 :=
  span_append (start := 1488) (lenA := 8) (lenB := 8) degreeInterval1488x8 degreeInterval1496x8
private theorem degreeInterval1472x32 : Span degreeCountOK 1472 32 :=
  span_append (start := 1472) (lenA := 16) (lenB := 16) degreeInterval1472x16 degreeInterval1488x16
theorem degreeBlock1472 : Span degreeCountOK 1472 32 := degreeInterval1472x32
end BinaryDeletion.Frozen.BD01
