import FrozenBD01Degrees01152
import FrozenBD01Degrees01184
import FrozenBD01Degrees01216
import FrozenBD01Degrees01248
import FrozenBD01Degrees01280
import FrozenBD01Degrees01312

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeInterval1152x64 : Span degreeCountOK 1152 64 :=
  span_append (start := 1152) (lenA := 32) (lenB := 32) degreeBlock1152 degreeBlock1184
private theorem degreeInterval1216x64 : Span degreeCountOK 1216 64 :=
  span_append (start := 1216) (lenA := 32) (lenB := 32) degreeBlock1216 degreeBlock1248
private theorem degreeInterval1280x64 : Span degreeCountOK 1280 64 :=
  span_append (start := 1280) (lenA := 32) (lenB := 32) degreeBlock1280 degreeBlock1312
private theorem degreeInterval1152x128 : Span degreeCountOK 1152 128 :=
  span_append (start := 1152) (lenA := 64) (lenB := 64) degreeInterval1152x64 degreeInterval1216x64
private theorem degreeInterval1152x192 : Span degreeCountOK 1152 192 :=
  span_append (start := 1152) (lenA := 128) (lenB := 64) degreeInterval1152x128 degreeInterval1280x64
theorem degreeChecked1152x192 : Span degreeCountOK 1152 192 := degreeInterval1152x192
end BinaryDeletion.Frozen.BD01
