import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck1664 : Span degreeCountOK 1664 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1668 : Span degreeCountOK 1668 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1672 : Span degreeCountOK 1672 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1676 : Span degreeCountOK 1676 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1680 : Span degreeCountOK 1680 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1684 : Span degreeCountOK 1684 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1688 : Span degreeCountOK 1688 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1692 : Span degreeCountOK 1692 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval1664x8 : Span degreeCountOK 1664 8 :=
  span_append (start := 1664) (lenA := 4) (lenB := 4) degreeCheck1664 degreeCheck1668
private theorem degreeInterval1672x8 : Span degreeCountOK 1672 8 :=
  span_append (start := 1672) (lenA := 4) (lenB := 4) degreeCheck1672 degreeCheck1676
private theorem degreeInterval1680x8 : Span degreeCountOK 1680 8 :=
  span_append (start := 1680) (lenA := 4) (lenB := 4) degreeCheck1680 degreeCheck1684
private theorem degreeInterval1688x8 : Span degreeCountOK 1688 8 :=
  span_append (start := 1688) (lenA := 4) (lenB := 4) degreeCheck1688 degreeCheck1692
private theorem degreeInterval1664x16 : Span degreeCountOK 1664 16 :=
  span_append (start := 1664) (lenA := 8) (lenB := 8) degreeInterval1664x8 degreeInterval1672x8
private theorem degreeInterval1680x16 : Span degreeCountOK 1680 16 :=
  span_append (start := 1680) (lenA := 8) (lenB := 8) degreeInterval1680x8 degreeInterval1688x8
private theorem degreeInterval1664x32 : Span degreeCountOK 1664 32 :=
  span_append (start := 1664) (lenA := 16) (lenB := 16) degreeInterval1664x16 degreeInterval1680x16
theorem degreeBlock1664 : Span degreeCountOK 1664 32 := degreeInterval1664x32
end BinaryDeletion.Frozen.BD01
