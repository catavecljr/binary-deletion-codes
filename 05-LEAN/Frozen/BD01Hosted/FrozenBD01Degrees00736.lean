import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck736 : Span degreeCountOK 736 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck740 : Span degreeCountOK 740 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck744 : Span degreeCountOK 744 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck748 : Span degreeCountOK 748 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck752 : Span degreeCountOK 752 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck756 : Span degreeCountOK 756 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck760 : Span degreeCountOK 760 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck764 : Span degreeCountOK 764 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval736x8 : Span degreeCountOK 736 8 :=
  span_append (start := 736) (lenA := 4) (lenB := 4) degreeCheck736 degreeCheck740
private theorem degreeInterval744x8 : Span degreeCountOK 744 8 :=
  span_append (start := 744) (lenA := 4) (lenB := 4) degreeCheck744 degreeCheck748
private theorem degreeInterval752x8 : Span degreeCountOK 752 8 :=
  span_append (start := 752) (lenA := 4) (lenB := 4) degreeCheck752 degreeCheck756
private theorem degreeInterval760x8 : Span degreeCountOK 760 8 :=
  span_append (start := 760) (lenA := 4) (lenB := 4) degreeCheck760 degreeCheck764
private theorem degreeInterval736x16 : Span degreeCountOK 736 16 :=
  span_append (start := 736) (lenA := 8) (lenB := 8) degreeInterval736x8 degreeInterval744x8
private theorem degreeInterval752x16 : Span degreeCountOK 752 16 :=
  span_append (start := 752) (lenA := 8) (lenB := 8) degreeInterval752x8 degreeInterval760x8
private theorem degreeInterval736x32 : Span degreeCountOK 736 32 :=
  span_append (start := 736) (lenA := 16) (lenB := 16) degreeInterval736x16 degreeInterval752x16
theorem degreeBlock736 : Span degreeCountOK 736 32 := degreeInterval736x32
end BinaryDeletion.Frozen.BD01
