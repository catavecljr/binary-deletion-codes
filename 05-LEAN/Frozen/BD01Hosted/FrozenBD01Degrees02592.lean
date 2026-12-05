import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck2592 : Span degreeCountOK 2592 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2596 : Span degreeCountOK 2596 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2600 : Span degreeCountOK 2600 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2604 : Span degreeCountOK 2604 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2608 : Span degreeCountOK 2608 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2612 : Span degreeCountOK 2612 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2616 : Span degreeCountOK 2616 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2620 : Span degreeCountOK 2620 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval2592x8 : Span degreeCountOK 2592 8 :=
  span_append (start := 2592) (lenA := 4) (lenB := 4) degreeCheck2592 degreeCheck2596
private theorem degreeInterval2600x8 : Span degreeCountOK 2600 8 :=
  span_append (start := 2600) (lenA := 4) (lenB := 4) degreeCheck2600 degreeCheck2604
private theorem degreeInterval2608x8 : Span degreeCountOK 2608 8 :=
  span_append (start := 2608) (lenA := 4) (lenB := 4) degreeCheck2608 degreeCheck2612
private theorem degreeInterval2616x8 : Span degreeCountOK 2616 8 :=
  span_append (start := 2616) (lenA := 4) (lenB := 4) degreeCheck2616 degreeCheck2620
private theorem degreeInterval2592x16 : Span degreeCountOK 2592 16 :=
  span_append (start := 2592) (lenA := 8) (lenB := 8) degreeInterval2592x8 degreeInterval2600x8
private theorem degreeInterval2608x16 : Span degreeCountOK 2608 16 :=
  span_append (start := 2608) (lenA := 8) (lenB := 8) degreeInterval2608x8 degreeInterval2616x8
private theorem degreeInterval2592x32 : Span degreeCountOK 2592 32 :=
  span_append (start := 2592) (lenA := 16) (lenB := 16) degreeInterval2592x16 degreeInterval2608x16
theorem degreeBlock2592 : Span degreeCountOK 2592 32 := degreeInterval2592x32
end BinaryDeletion.Frozen.BD01
