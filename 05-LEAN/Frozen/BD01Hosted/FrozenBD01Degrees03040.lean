import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck3040 : Span degreeCountOK 3040 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3044 : Span degreeCountOK 3044 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3048 : Span degreeCountOK 3048 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3052 : Span degreeCountOK 3052 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3056 : Span degreeCountOK 3056 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3060 : Span degreeCountOK 3060 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3064 : Span degreeCountOK 3064 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck3068 : Span degreeCountOK 3068 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval3040x8 : Span degreeCountOK 3040 8 :=
  span_append (start := 3040) (lenA := 4) (lenB := 4) degreeCheck3040 degreeCheck3044
private theorem degreeInterval3048x8 : Span degreeCountOK 3048 8 :=
  span_append (start := 3048) (lenA := 4) (lenB := 4) degreeCheck3048 degreeCheck3052
private theorem degreeInterval3056x8 : Span degreeCountOK 3056 8 :=
  span_append (start := 3056) (lenA := 4) (lenB := 4) degreeCheck3056 degreeCheck3060
private theorem degreeInterval3064x8 : Span degreeCountOK 3064 8 :=
  span_append (start := 3064) (lenA := 4) (lenB := 4) degreeCheck3064 degreeCheck3068
private theorem degreeInterval3040x16 : Span degreeCountOK 3040 16 :=
  span_append (start := 3040) (lenA := 8) (lenB := 8) degreeInterval3040x8 degreeInterval3048x8
private theorem degreeInterval3056x16 : Span degreeCountOK 3056 16 :=
  span_append (start := 3056) (lenA := 8) (lenB := 8) degreeInterval3056x8 degreeInterval3064x8
private theorem degreeInterval3040x32 : Span degreeCountOK 3040 32 :=
  span_append (start := 3040) (lenA := 16) (lenB := 16) degreeInterval3040x16 degreeInterval3056x16
theorem degreeBlock3040 : Span degreeCountOK 3040 32 := degreeInterval3040x32
end BinaryDeletion.Frozen.BD01
