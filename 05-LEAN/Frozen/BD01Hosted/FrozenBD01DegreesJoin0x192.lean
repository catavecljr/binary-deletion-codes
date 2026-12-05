import FrozenBD01Degrees00000
import FrozenBD01Degrees00032
import FrozenBD01Degrees00064
import FrozenBD01Degrees00096
import FrozenBD01Degrees00128
import FrozenBD01Degrees00160

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeInterval0x64 : Span degreeCountOK 0 64 :=
  span_append (start := 0) (lenA := 32) (lenB := 32) degreeBlock0 degreeBlock32
private theorem degreeInterval64x64 : Span degreeCountOK 64 64 :=
  span_append (start := 64) (lenA := 32) (lenB := 32) degreeBlock64 degreeBlock96
private theorem degreeInterval128x64 : Span degreeCountOK 128 64 :=
  span_append (start := 128) (lenA := 32) (lenB := 32) degreeBlock128 degreeBlock160
private theorem degreeInterval0x128 : Span degreeCountOK 0 128 :=
  span_append (start := 0) (lenA := 64) (lenB := 64) degreeInterval0x64 degreeInterval64x64
private theorem degreeInterval0x192 : Span degreeCountOK 0 192 :=
  span_append (start := 0) (lenA := 128) (lenB := 64) degreeInterval0x128 degreeInterval128x64
theorem degreeChecked0x192 : Span degreeCountOK 0 192 := degreeInterval0x192
end BinaryDeletion.Frozen.BD01
