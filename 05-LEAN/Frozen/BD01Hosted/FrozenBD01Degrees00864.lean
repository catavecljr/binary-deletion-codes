import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck864 : Span degreeCountOK 864 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck868 : Span degreeCountOK 868 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck872 : Span degreeCountOK 872 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck876 : Span degreeCountOK 876 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck880 : Span degreeCountOK 880 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck884 : Span degreeCountOK 884 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck888 : Span degreeCountOK 888 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck892 : Span degreeCountOK 892 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval864x8 : Span degreeCountOK 864 8 :=
  span_append (start := 864) (lenA := 4) (lenB := 4) degreeCheck864 degreeCheck868
private theorem degreeInterval872x8 : Span degreeCountOK 872 8 :=
  span_append (start := 872) (lenA := 4) (lenB := 4) degreeCheck872 degreeCheck876
private theorem degreeInterval880x8 : Span degreeCountOK 880 8 :=
  span_append (start := 880) (lenA := 4) (lenB := 4) degreeCheck880 degreeCheck884
private theorem degreeInterval888x8 : Span degreeCountOK 888 8 :=
  span_append (start := 888) (lenA := 4) (lenB := 4) degreeCheck888 degreeCheck892
private theorem degreeInterval864x16 : Span degreeCountOK 864 16 :=
  span_append (start := 864) (lenA := 8) (lenB := 8) degreeInterval864x8 degreeInterval872x8
private theorem degreeInterval880x16 : Span degreeCountOK 880 16 :=
  span_append (start := 880) (lenA := 8) (lenB := 8) degreeInterval880x8 degreeInterval888x8
private theorem degreeInterval864x32 : Span degreeCountOK 864 32 :=
  span_append (start := 864) (lenA := 16) (lenB := 16) degreeInterval864x16 degreeInterval880x16
theorem degreeBlock864 : Span degreeCountOK 864 32 := degreeInterval864x32
end BinaryDeletion.Frozen.BD01
