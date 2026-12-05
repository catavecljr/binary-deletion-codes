import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck1536 : Span degreeCountOK 1536 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1540 : Span degreeCountOK 1540 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1544 : Span degreeCountOK 1544 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1548 : Span degreeCountOK 1548 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1552 : Span degreeCountOK 1552 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1556 : Span degreeCountOK 1556 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1560 : Span degreeCountOK 1560 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1564 : Span degreeCountOK 1564 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval1536x8 : Span degreeCountOK 1536 8 :=
  span_append (start := 1536) (lenA := 4) (lenB := 4) degreeCheck1536 degreeCheck1540
private theorem degreeInterval1544x8 : Span degreeCountOK 1544 8 :=
  span_append (start := 1544) (lenA := 4) (lenB := 4) degreeCheck1544 degreeCheck1548
private theorem degreeInterval1552x8 : Span degreeCountOK 1552 8 :=
  span_append (start := 1552) (lenA := 4) (lenB := 4) degreeCheck1552 degreeCheck1556
private theorem degreeInterval1560x8 : Span degreeCountOK 1560 8 :=
  span_append (start := 1560) (lenA := 4) (lenB := 4) degreeCheck1560 degreeCheck1564
private theorem degreeInterval1536x16 : Span degreeCountOK 1536 16 :=
  span_append (start := 1536) (lenA := 8) (lenB := 8) degreeInterval1536x8 degreeInterval1544x8
private theorem degreeInterval1552x16 : Span degreeCountOK 1552 16 :=
  span_append (start := 1552) (lenA := 8) (lenB := 8) degreeInterval1552x8 degreeInterval1560x8
private theorem degreeInterval1536x32 : Span degreeCountOK 1536 32 :=
  span_append (start := 1536) (lenA := 16) (lenB := 16) degreeInterval1536x16 degreeInterval1552x16
theorem degreeBlock1536 : Span degreeCountOK 1536 32 := degreeInterval1536x32
end BinaryDeletion.Frozen.BD01
