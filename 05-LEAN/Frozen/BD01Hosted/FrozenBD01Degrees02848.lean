import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck2848 : Span degreeCountOK 2848 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2852 : Span degreeCountOK 2852 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2856 : Span degreeCountOK 2856 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2860 : Span degreeCountOK 2860 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2864 : Span degreeCountOK 2864 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2868 : Span degreeCountOK 2868 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2872 : Span degreeCountOK 2872 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck2876 : Span degreeCountOK 2876 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval2848x8 : Span degreeCountOK 2848 8 :=
  span_append (start := 2848) (lenA := 4) (lenB := 4) degreeCheck2848 degreeCheck2852
private theorem degreeInterval2856x8 : Span degreeCountOK 2856 8 :=
  span_append (start := 2856) (lenA := 4) (lenB := 4) degreeCheck2856 degreeCheck2860
private theorem degreeInterval2864x8 : Span degreeCountOK 2864 8 :=
  span_append (start := 2864) (lenA := 4) (lenB := 4) degreeCheck2864 degreeCheck2868
private theorem degreeInterval2872x8 : Span degreeCountOK 2872 8 :=
  span_append (start := 2872) (lenA := 4) (lenB := 4) degreeCheck2872 degreeCheck2876
private theorem degreeInterval2848x16 : Span degreeCountOK 2848 16 :=
  span_append (start := 2848) (lenA := 8) (lenB := 8) degreeInterval2848x8 degreeInterval2856x8
private theorem degreeInterval2864x16 : Span degreeCountOK 2864 16 :=
  span_append (start := 2864) (lenA := 8) (lenB := 8) degreeInterval2864x8 degreeInterval2872x8
private theorem degreeInterval2848x32 : Span degreeCountOK 2848 32 :=
  span_append (start := 2848) (lenA := 16) (lenB := 16) degreeInterval2848x16 degreeInterval2864x16
theorem degreeBlock2848 : Span degreeCountOK 2848 32 := degreeInterval2848x32
end BinaryDeletion.Frozen.BD01
