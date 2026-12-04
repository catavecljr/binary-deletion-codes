import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck1248 : Span degreeCountOK 1248 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1252 : Span degreeCountOK 1252 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1256 : Span degreeCountOK 1256 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1260 : Span degreeCountOK 1260 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1264 : Span degreeCountOK 1264 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1268 : Span degreeCountOK 1268 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1272 : Span degreeCountOK 1272 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1276 : Span degreeCountOK 1276 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval1248x8 : Span degreeCountOK 1248 8 :=
  span_append (start := 1248) (lenA := 4) (lenB := 4) degreeCheck1248 degreeCheck1252
private theorem degreeInterval1256x8 : Span degreeCountOK 1256 8 :=
  span_append (start := 1256) (lenA := 4) (lenB := 4) degreeCheck1256 degreeCheck1260
private theorem degreeInterval1264x8 : Span degreeCountOK 1264 8 :=
  span_append (start := 1264) (lenA := 4) (lenB := 4) degreeCheck1264 degreeCheck1268
private theorem degreeInterval1272x8 : Span degreeCountOK 1272 8 :=
  span_append (start := 1272) (lenA := 4) (lenB := 4) degreeCheck1272 degreeCheck1276
private theorem degreeInterval1248x16 : Span degreeCountOK 1248 16 :=
  span_append (start := 1248) (lenA := 8) (lenB := 8) degreeInterval1248x8 degreeInterval1256x8
private theorem degreeInterval1264x16 : Span degreeCountOK 1264 16 :=
  span_append (start := 1264) (lenA := 8) (lenB := 8) degreeInterval1264x8 degreeInterval1272x8
private theorem degreeInterval1248x32 : Span degreeCountOK 1248 32 :=
  span_append (start := 1248) (lenA := 16) (lenB := 16) degreeInterval1248x16 degreeInterval1264x16
theorem degreeBlock1248 : Span degreeCountOK 1248 32 := degreeInterval1248x32
end BinaryDeletion.Frozen.BD01
