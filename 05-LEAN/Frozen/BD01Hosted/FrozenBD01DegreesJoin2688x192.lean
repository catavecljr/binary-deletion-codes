import FrozenBD01Degrees02688
import FrozenBD01Degrees02720
import FrozenBD01Degrees02752
import FrozenBD01Degrees02784
import FrozenBD01Degrees02816
import FrozenBD01Degrees02848

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeInterval2688x64 : Span degreeCountOK 2688 64 :=
  span_append (start := 2688) (lenA := 32) (lenB := 32) degreeBlock2688 degreeBlock2720
private theorem degreeInterval2752x64 : Span degreeCountOK 2752 64 :=
  span_append (start := 2752) (lenA := 32) (lenB := 32) degreeBlock2752 degreeBlock2784
private theorem degreeInterval2816x64 : Span degreeCountOK 2816 64 :=
  span_append (start := 2816) (lenA := 32) (lenB := 32) degreeBlock2816 degreeBlock2848
private theorem degreeInterval2688x128 : Span degreeCountOK 2688 128 :=
  span_append (start := 2688) (lenA := 64) (lenB := 64) degreeInterval2688x64 degreeInterval2752x64
private theorem degreeInterval2688x192 : Span degreeCountOK 2688 192 :=
  span_append (start := 2688) (lenA := 128) (lenB := 64) degreeInterval2688x128 degreeInterval2816x64
theorem degreeChecked2688x192 : Span degreeCountOK 2688 192 := degreeInterval2688x192
end BinaryDeletion.Frozen.BD01
