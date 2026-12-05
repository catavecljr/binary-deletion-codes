import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck2528 : Span degreeCountOK 2528 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2532 : Span degreeCountOK 2532 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2536 : Span degreeCountOK 2536 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2540 : Span degreeCountOK 2540 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2544 : Span degreeCountOK 2544 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2548 : Span degreeCountOK 2548 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2552 : Span degreeCountOK 2552 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2556 : Span degreeCountOK 2556 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval2528x8 : Span degreeCountOK 2528 8 :=
  span_append (start := 2528) (lenA := 4) (lenB := 4) degreeCheck2528 degreeCheck2532
private theorem degreeInterval2536x8 : Span degreeCountOK 2536 8 :=
  span_append (start := 2536) (lenA := 4) (lenB := 4) degreeCheck2536 degreeCheck2540
private theorem degreeInterval2544x8 : Span degreeCountOK 2544 8 :=
  span_append (start := 2544) (lenA := 4) (lenB := 4) degreeCheck2544 degreeCheck2548
private theorem degreeInterval2552x8 : Span degreeCountOK 2552 8 :=
  span_append (start := 2552) (lenA := 4) (lenB := 4) degreeCheck2552 degreeCheck2556
private theorem degreeInterval2528x16 : Span degreeCountOK 2528 16 :=
  span_append (start := 2528) (lenA := 8) (lenB := 8) degreeInterval2528x8 degreeInterval2536x8
private theorem degreeInterval2544x16 : Span degreeCountOK 2544 16 :=
  span_append (start := 2544) (lenA := 8) (lenB := 8) degreeInterval2544x8 degreeInterval2552x8
private theorem degreeInterval2528x32 : Span degreeCountOK 2528 32 :=
  span_append (start := 2528) (lenA := 16) (lenB := 16) degreeInterval2528x16 degreeInterval2544x16
theorem degreeBlock2528 : Span degreeCountOK 2528 32 := degreeInterval2528x32
end BinaryDeletion.Frozen.BD01
