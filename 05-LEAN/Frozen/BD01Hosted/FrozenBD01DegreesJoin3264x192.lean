import FrozenBD01Degrees03264
import FrozenBD01Degrees03296
import FrozenBD01Degrees03328
import FrozenBD01Degrees03360
import FrozenBD01Degrees03392
import FrozenBD01Degrees03424

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeInterval3264x64 : Span degreeCountOK 3264 64 :=
  span_append (start := 3264) (lenA := 32) (lenB := 32) degreeBlock3264 degreeBlock3296
private theorem degreeInterval3328x64 : Span degreeCountOK 3328 64 :=
  span_append (start := 3328) (lenA := 32) (lenB := 32) degreeBlock3328 degreeBlock3360
private theorem degreeInterval3392x64 : Span degreeCountOK 3392 64 :=
  span_append (start := 3392) (lenA := 32) (lenB := 32) degreeBlock3392 degreeBlock3424
private theorem degreeInterval3264x128 : Span degreeCountOK 3264 128 :=
  span_append (start := 3264) (lenA := 64) (lenB := 64) degreeInterval3264x64 degreeInterval3328x64
private theorem degreeInterval3264x192 : Span degreeCountOK 3264 192 :=
  span_append (start := 3264) (lenA := 128) (lenB := 64) degreeInterval3264x128 degreeInterval3392x64
theorem degreeChecked3264x192 : Span degreeCountOK 3264 192 := degreeInterval3264x192
end BinaryDeletion.Frozen.BD01
