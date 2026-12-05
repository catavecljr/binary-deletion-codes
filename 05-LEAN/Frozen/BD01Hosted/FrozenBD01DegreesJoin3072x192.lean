import FrozenBD01Degrees03072
import FrozenBD01Degrees03104
import FrozenBD01Degrees03136
import FrozenBD01Degrees03168
import FrozenBD01Degrees03200
import FrozenBD01Degrees03232

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeInterval3072x64 : Span degreeCountOK 3072 64 :=
  span_append (start := 3072) (lenA := 32) (lenB := 32) degreeBlock3072 degreeBlock3104
private theorem degreeInterval3136x64 : Span degreeCountOK 3136 64 :=
  span_append (start := 3136) (lenA := 32) (lenB := 32) degreeBlock3136 degreeBlock3168
private theorem degreeInterval3200x64 : Span degreeCountOK 3200 64 :=
  span_append (start := 3200) (lenA := 32) (lenB := 32) degreeBlock3200 degreeBlock3232
private theorem degreeInterval3072x128 : Span degreeCountOK 3072 128 :=
  span_append (start := 3072) (lenA := 64) (lenB := 64) degreeInterval3072x64 degreeInterval3136x64
private theorem degreeInterval3072x192 : Span degreeCountOK 3072 192 :=
  span_append (start := 3072) (lenA := 128) (lenB := 64) degreeInterval3072x128 degreeInterval3200x64
theorem degreeChecked3072x192 : Span degreeCountOK 3072 192 := degreeInterval3072x192
end BinaryDeletion.Frozen.BD01
