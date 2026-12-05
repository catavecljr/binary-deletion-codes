import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck1760 : Span degreeCountOK 1760 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1764 : Span degreeCountOK 1764 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1768 : Span degreeCountOK 1768 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1772 : Span degreeCountOK 1772 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1776 : Span degreeCountOK 1776 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1780 : Span degreeCountOK 1780 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1784 : Span degreeCountOK 1784 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck1788 : Span degreeCountOK 1788 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval1760x8 : Span degreeCountOK 1760 8 :=
  span_append (start := 1760) (lenA := 4) (lenB := 4) degreeCheck1760 degreeCheck1764
private theorem degreeInterval1768x8 : Span degreeCountOK 1768 8 :=
  span_append (start := 1768) (lenA := 4) (lenB := 4) degreeCheck1768 degreeCheck1772
private theorem degreeInterval1776x8 : Span degreeCountOK 1776 8 :=
  span_append (start := 1776) (lenA := 4) (lenB := 4) degreeCheck1776 degreeCheck1780
private theorem degreeInterval1784x8 : Span degreeCountOK 1784 8 :=
  span_append (start := 1784) (lenA := 4) (lenB := 4) degreeCheck1784 degreeCheck1788
private theorem degreeInterval1760x16 : Span degreeCountOK 1760 16 :=
  span_append (start := 1760) (lenA := 8) (lenB := 8) degreeInterval1760x8 degreeInterval1768x8
private theorem degreeInterval1776x16 : Span degreeCountOK 1776 16 :=
  span_append (start := 1776) (lenA := 8) (lenB := 8) degreeInterval1776x8 degreeInterval1784x8
private theorem degreeInterval1760x32 : Span degreeCountOK 1760 32 :=
  span_append (start := 1760) (lenA := 16) (lenB := 16) degreeInterval1760x16 degreeInterval1776x16
theorem degreeBlock1760 : Span degreeCountOK 1760 32 := degreeInterval1760x32
end BinaryDeletion.Frozen.BD01
