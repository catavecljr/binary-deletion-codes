import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck448 : Span degreeCountOK 448 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck452 : Span degreeCountOK 452 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck456 : Span degreeCountOK 456 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck460 : Span degreeCountOK 460 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck464 : Span degreeCountOK 464 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck468 : Span degreeCountOK 468 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck472 : Span degreeCountOK 472 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck476 : Span degreeCountOK 476 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval448x8 : Span degreeCountOK 448 8 :=
  span_append (start := 448) (lenA := 4) (lenB := 4) degreeCheck448 degreeCheck452
private theorem degreeInterval456x8 : Span degreeCountOK 456 8 :=
  span_append (start := 456) (lenA := 4) (lenB := 4) degreeCheck456 degreeCheck460
private theorem degreeInterval464x8 : Span degreeCountOK 464 8 :=
  span_append (start := 464) (lenA := 4) (lenB := 4) degreeCheck464 degreeCheck468
private theorem degreeInterval472x8 : Span degreeCountOK 472 8 :=
  span_append (start := 472) (lenA := 4) (lenB := 4) degreeCheck472 degreeCheck476
private theorem degreeInterval448x16 : Span degreeCountOK 448 16 :=
  span_append (start := 448) (lenA := 8) (lenB := 8) degreeInterval448x8 degreeInterval456x8
private theorem degreeInterval464x16 : Span degreeCountOK 464 16 :=
  span_append (start := 464) (lenA := 8) (lenB := 8) degreeInterval464x8 degreeInterval472x8
private theorem degreeInterval448x32 : Span degreeCountOK 448 32 :=
  span_append (start := 448) (lenA := 16) (lenB := 16) degreeInterval448x16 degreeInterval464x16
theorem degreeBlock448 : Span degreeCountOK 448 32 := degreeInterval448x32
end BinaryDeletion.Frozen.BD01
