import FrozenBD01DegreesBase

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeCheck672 : Span degreeCountOK 672 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck676 : Span degreeCountOK 676 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck680 : Span degreeCountOK 680 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck684 : Span degreeCountOK 684 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck688 : Span degreeCountOK 688 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck692 : Span degreeCountOK 692 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck696 : Span degreeCountOK 696 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeCheck700 : Span degreeCountOK 700 4 := by
  apply span_of_check
  decide +kernel
private theorem degreeInterval672x8 : Span degreeCountOK 672 8 :=
  span_append (start := 672) (lenA := 4) (lenB := 4) degreeCheck672 degreeCheck676
private theorem degreeInterval680x8 : Span degreeCountOK 680 8 :=
  span_append (start := 680) (lenA := 4) (lenB := 4) degreeCheck680 degreeCheck684
private theorem degreeInterval688x8 : Span degreeCountOK 688 8 :=
  span_append (start := 688) (lenA := 4) (lenB := 4) degreeCheck688 degreeCheck692
private theorem degreeInterval696x8 : Span degreeCountOK 696 8 :=
  span_append (start := 696) (lenA := 4) (lenB := 4) degreeCheck696 degreeCheck700
private theorem degreeInterval672x16 : Span degreeCountOK 672 16 :=
  span_append (start := 672) (lenA := 8) (lenB := 8) degreeInterval672x8 degreeInterval680x8
private theorem degreeInterval688x16 : Span degreeCountOK 688 16 :=
  span_append (start := 688) (lenA := 8) (lenB := 8) degreeInterval688x8 degreeInterval696x8
private theorem degreeInterval672x32 : Span degreeCountOK 672 32 :=
  span_append (start := 672) (lenA := 16) (lenB := 16) degreeInterval672x16 degreeInterval688x16
theorem degreeBlock672 : Span degreeCountOK 672 32 := degreeInterval672x32
end BinaryDeletion.Frozen.BD01
