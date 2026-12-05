import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck544 : Span degreeCountOK 544 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck548 : Span degreeCountOK 548 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck552 : Span degreeCountOK 552 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck556 : Span degreeCountOK 556 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck560 : Span degreeCountOK 560 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck564 : Span degreeCountOK 564 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck568 : Span degreeCountOK 568 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck572 : Span degreeCountOK 572 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval544x8 : Span degreeCountOK 544 8 :=
  span_append (start := 544) (lenA := 4) (lenB := 4) degreeCheck544 degreeCheck548
private theorem degreeInterval552x8 : Span degreeCountOK 552 8 :=
  span_append (start := 552) (lenA := 4) (lenB := 4) degreeCheck552 degreeCheck556
private theorem degreeInterval560x8 : Span degreeCountOK 560 8 :=
  span_append (start := 560) (lenA := 4) (lenB := 4) degreeCheck560 degreeCheck564
private theorem degreeInterval568x8 : Span degreeCountOK 568 8 :=
  span_append (start := 568) (lenA := 4) (lenB := 4) degreeCheck568 degreeCheck572
private theorem degreeInterval544x16 : Span degreeCountOK 544 16 :=
  span_append (start := 544) (lenA := 8) (lenB := 8) degreeInterval544x8 degreeInterval552x8
private theorem degreeInterval560x16 : Span degreeCountOK 560 16 :=
  span_append (start := 560) (lenA := 8) (lenB := 8) degreeInterval560x8 degreeInterval568x8
private theorem degreeInterval544x32 : Span degreeCountOK 544 32 :=
  span_append (start := 544) (lenA := 16) (lenB := 16) degreeInterval544x16 degreeInterval560x16
theorem degreeBlock544 : Span degreeCountOK 544 32 := degreeInterval544x32
end BinaryDeletion.Frozen.BD01
