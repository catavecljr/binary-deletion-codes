import FrozenBD01Degrees00192
import FrozenBD01Degrees00224
import FrozenBD01Degrees00256
import FrozenBD01Degrees00288
import FrozenBD01Degrees00320
import FrozenBD01Degrees00352

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeInterval192x64 : Span degreeCountOK 192 64 :=
  span_append (start := 192) (lenA := 32) (lenB := 32) degreeBlock192 degreeBlock224
private theorem degreeInterval256x64 : Span degreeCountOK 256 64 :=
  span_append (start := 256) (lenA := 32) (lenB := 32) degreeBlock256 degreeBlock288
private theorem degreeInterval320x64 : Span degreeCountOK 320 64 :=
  span_append (start := 320) (lenA := 32) (lenB := 32) degreeBlock320 degreeBlock352
private theorem degreeInterval192x128 : Span degreeCountOK 192 128 :=
  span_append (start := 192) (lenA := 64) (lenB := 64) degreeInterval192x64 degreeInterval256x64
private theorem degreeInterval192x192 : Span degreeCountOK 192 192 :=
  span_append (start := 192) (lenA := 128) (lenB := 64) degreeInterval192x128 degreeInterval320x64
theorem degreeChecked192x192 : Span degreeCountOK 192 192 := degreeInterval192x192
end BinaryDeletion.Frozen.BD01
