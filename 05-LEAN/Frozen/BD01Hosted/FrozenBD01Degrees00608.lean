import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck608 : Span degreeCountOK 608 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck612 : Span degreeCountOK 612 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck616 : Span degreeCountOK 616 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck620 : Span degreeCountOK 620 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck624 : Span degreeCountOK 624 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck628 : Span degreeCountOK 628 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck632 : Span degreeCountOK 632 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck636 : Span degreeCountOK 636 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval608x8 : Span degreeCountOK 608 8 :=
  span_append (start := 608) (lenA := 4) (lenB := 4) degreeCheck608 degreeCheck612
private theorem degreeInterval616x8 : Span degreeCountOK 616 8 :=
  span_append (start := 616) (lenA := 4) (lenB := 4) degreeCheck616 degreeCheck620
private theorem degreeInterval624x8 : Span degreeCountOK 624 8 :=
  span_append (start := 624) (lenA := 4) (lenB := 4) degreeCheck624 degreeCheck628
private theorem degreeInterval632x8 : Span degreeCountOK 632 8 :=
  span_append (start := 632) (lenA := 4) (lenB := 4) degreeCheck632 degreeCheck636
private theorem degreeInterval608x16 : Span degreeCountOK 608 16 :=
  span_append (start := 608) (lenA := 8) (lenB := 8) degreeInterval608x8 degreeInterval616x8
private theorem degreeInterval624x16 : Span degreeCountOK 624 16 :=
  span_append (start := 624) (lenA := 8) (lenB := 8) degreeInterval624x8 degreeInterval632x8
private theorem degreeInterval608x32 : Span degreeCountOK 608 32 :=
  span_append (start := 608) (lenA := 16) (lenB := 16) degreeInterval608x16 degreeInterval624x16
theorem degreeBlock608 : Span degreeCountOK 608 32 := degreeInterval608x32
end BinaryDeletion.Frozen.BD01
