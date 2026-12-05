import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck1984 : Span degreeCountOK 1984 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1988 : Span degreeCountOK 1988 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1992 : Span degreeCountOK 1992 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1996 : Span degreeCountOK 1996 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2000 : Span degreeCountOK 2000 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2004 : Span degreeCountOK 2004 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2008 : Span degreeCountOK 2008 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2012 : Span degreeCountOK 2012 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval1984x8 : Span degreeCountOK 1984 8 :=
  span_append (start := 1984) (lenA := 4) (lenB := 4) degreeCheck1984 degreeCheck1988
private theorem degreeInterval1992x8 : Span degreeCountOK 1992 8 :=
  span_append (start := 1992) (lenA := 4) (lenB := 4) degreeCheck1992 degreeCheck1996
private theorem degreeInterval2000x8 : Span degreeCountOK 2000 8 :=
  span_append (start := 2000) (lenA := 4) (lenB := 4) degreeCheck2000 degreeCheck2004
private theorem degreeInterval2008x8 : Span degreeCountOK 2008 8 :=
  span_append (start := 2008) (lenA := 4) (lenB := 4) degreeCheck2008 degreeCheck2012
private theorem degreeInterval1984x16 : Span degreeCountOK 1984 16 :=
  span_append (start := 1984) (lenA := 8) (lenB := 8) degreeInterval1984x8 degreeInterval1992x8
private theorem degreeInterval2000x16 : Span degreeCountOK 2000 16 :=
  span_append (start := 2000) (lenA := 8) (lenB := 8) degreeInterval2000x8 degreeInterval2008x8
private theorem degreeInterval1984x32 : Span degreeCountOK 1984 32 :=
  span_append (start := 1984) (lenA := 16) (lenB := 16) degreeInterval1984x16 degreeInterval2000x16
theorem degreeBlock1984 : Span degreeCountOK 1984 32 := degreeInterval1984x32
end BinaryDeletion.Frozen.BD01
