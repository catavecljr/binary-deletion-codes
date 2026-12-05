import FrozenBD01Degrees02112
import FrozenBD01Degrees02144
import FrozenBD01Degrees02176
import FrozenBD01Degrees02208
import FrozenBD01Degrees02240
import FrozenBD01Degrees02272

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeInterval2112x64 : Span degreeCountOK 2112 64 :=
  span_append (start := 2112) (lenA := 32) (lenB := 32) degreeBlock2112 degreeBlock2144
private theorem degreeInterval2176x64 : Span degreeCountOK 2176 64 :=
  span_append (start := 2176) (lenA := 32) (lenB := 32) degreeBlock2176 degreeBlock2208
private theorem degreeInterval2240x64 : Span degreeCountOK 2240 64 :=
  span_append (start := 2240) (lenA := 32) (lenB := 32) degreeBlock2240 degreeBlock2272
private theorem degreeInterval2112x128 : Span degreeCountOK 2112 128 :=
  span_append (start := 2112) (lenA := 64) (lenB := 64) degreeInterval2112x64 degreeInterval2176x64
private theorem degreeInterval2112x192 : Span degreeCountOK 2112 192 :=
  span_append (start := 2112) (lenA := 128) (lenB := 64) degreeInterval2112x128 degreeInterval2240x64
theorem degreeChecked2112x192 : Span degreeCountOK 2112 192 := degreeInterval2112x192
end BinaryDeletion.Frozen.BD01
