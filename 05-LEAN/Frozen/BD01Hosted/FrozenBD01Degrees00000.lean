import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck0 : Span degreeCountOK 0 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck4 : Span degreeCountOK 4 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck8 : Span degreeCountOK 8 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck12 : Span degreeCountOK 12 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck16 : Span degreeCountOK 16 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck20 : Span degreeCountOK 20 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck24 : Span degreeCountOK 24 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck28 : Span degreeCountOK 28 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval0x8 : Span degreeCountOK 0 8 :=
  span_append (start := 0) (lenA := 4) (lenB := 4) degreeCheck0 degreeCheck4
private theorem degreeInterval8x8 : Span degreeCountOK 8 8 :=
  span_append (start := 8) (lenA := 4) (lenB := 4) degreeCheck8 degreeCheck12
private theorem degreeInterval16x8 : Span degreeCountOK 16 8 :=
  span_append (start := 16) (lenA := 4) (lenB := 4) degreeCheck16 degreeCheck20
private theorem degreeInterval24x8 : Span degreeCountOK 24 8 :=
  span_append (start := 24) (lenA := 4) (lenB := 4) degreeCheck24 degreeCheck28
private theorem degreeInterval0x16 : Span degreeCountOK 0 16 :=
  span_append (start := 0) (lenA := 8) (lenB := 8) degreeInterval0x8 degreeInterval8x8
private theorem degreeInterval16x16 : Span degreeCountOK 16 16 :=
  span_append (start := 16) (lenA := 8) (lenB := 8) degreeInterval16x8 degreeInterval24x8
private theorem degreeInterval0x32 : Span degreeCountOK 0 32 :=
  span_append (start := 0) (lenA := 16) (lenB := 16) degreeInterval0x16 degreeInterval16x16
theorem degreeBlock0 : Span degreeCountOK 0 32 := degreeInterval0x32
end BinaryDeletion.Frozen.BD01
