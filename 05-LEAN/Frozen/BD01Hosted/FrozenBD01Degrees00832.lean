import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck832 : Span degreeCountOK 832 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck836 : Span degreeCountOK 836 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck840 : Span degreeCountOK 840 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck844 : Span degreeCountOK 844 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck848 : Span degreeCountOK 848 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck852 : Span degreeCountOK 852 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck856 : Span degreeCountOK 856 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck860 : Span degreeCountOK 860 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval832x8 : Span degreeCountOK 832 8 :=
  span_append (start := 832) (lenA := 4) (lenB := 4) degreeCheck832 degreeCheck836
private theorem degreeInterval840x8 : Span degreeCountOK 840 8 :=
  span_append (start := 840) (lenA := 4) (lenB := 4) degreeCheck840 degreeCheck844
private theorem degreeInterval848x8 : Span degreeCountOK 848 8 :=
  span_append (start := 848) (lenA := 4) (lenB := 4) degreeCheck848 degreeCheck852
private theorem degreeInterval856x8 : Span degreeCountOK 856 8 :=
  span_append (start := 856) (lenA := 4) (lenB := 4) degreeCheck856 degreeCheck860
private theorem degreeInterval832x16 : Span degreeCountOK 832 16 :=
  span_append (start := 832) (lenA := 8) (lenB := 8) degreeInterval832x8 degreeInterval840x8
private theorem degreeInterval848x16 : Span degreeCountOK 848 16 :=
  span_append (start := 848) (lenA := 8) (lenB := 8) degreeInterval848x8 degreeInterval856x8
private theorem degreeInterval832x32 : Span degreeCountOK 832 32 :=
  span_append (start := 832) (lenA := 16) (lenB := 16) degreeInterval832x16 degreeInterval848x16
theorem degreeBlock832 : Span degreeCountOK 832 32 := degreeInterval832x32
end BinaryDeletion.Frozen.BD01
