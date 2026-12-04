import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck1056 : Span degreeCountOK 1056 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1060 : Span degreeCountOK 1060 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1064 : Span degreeCountOK 1064 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1068 : Span degreeCountOK 1068 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1072 : Span degreeCountOK 1072 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1076 : Span degreeCountOK 1076 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1080 : Span degreeCountOK 1080 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1084 : Span degreeCountOK 1084 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval1056x8 : Span degreeCountOK 1056 8 :=
  span_append (start := 1056) (lenA := 4) (lenB := 4) degreeCheck1056 degreeCheck1060
private theorem degreeInterval1064x8 : Span degreeCountOK 1064 8 :=
  span_append (start := 1064) (lenA := 4) (lenB := 4) degreeCheck1064 degreeCheck1068
private theorem degreeInterval1072x8 : Span degreeCountOK 1072 8 :=
  span_append (start := 1072) (lenA := 4) (lenB := 4) degreeCheck1072 degreeCheck1076
private theorem degreeInterval1080x8 : Span degreeCountOK 1080 8 :=
  span_append (start := 1080) (lenA := 4) (lenB := 4) degreeCheck1080 degreeCheck1084
private theorem degreeInterval1056x16 : Span degreeCountOK 1056 16 :=
  span_append (start := 1056) (lenA := 8) (lenB := 8) degreeInterval1056x8 degreeInterval1064x8
private theorem degreeInterval1072x16 : Span degreeCountOK 1072 16 :=
  span_append (start := 1072) (lenA := 8) (lenB := 8) degreeInterval1072x8 degreeInterval1080x8
private theorem degreeInterval1056x32 : Span degreeCountOK 1056 32 :=
  span_append (start := 1056) (lenA := 16) (lenB := 16) degreeInterval1056x16 degreeInterval1072x16
theorem degreeBlock1056 : Span degreeCountOK 1056 32 := degreeInterval1056x32
end BinaryDeletion.Frozen.BD01
