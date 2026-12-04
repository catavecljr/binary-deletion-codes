import FrozenBD01Degrees01920
import FrozenBD01Degrees01952
import FrozenBD01Degrees01984
import FrozenBD01Degrees02016
import FrozenBD01Degrees02048
import FrozenBD01Degrees02080

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeInterval1920x64 : Span degreeCountOK 1920 64 :=
  span_append (start := 1920) (lenA := 32) (lenB := 32) degreeBlock1920 degreeBlock1952
private theorem degreeInterval1984x64 : Span degreeCountOK 1984 64 :=
  span_append (start := 1984) (lenA := 32) (lenB := 32) degreeBlock1984 degreeBlock2016
private theorem degreeInterval2048x64 : Span degreeCountOK 2048 64 :=
  span_append (start := 2048) (lenA := 32) (lenB := 32) degreeBlock2048 degreeBlock2080
private theorem degreeInterval1920x128 : Span degreeCountOK 1920 128 :=
  span_append (start := 1920) (lenA := 64) (lenB := 64) degreeInterval1920x64 degreeInterval1984x64
private theorem degreeInterval1920x192 : Span degreeCountOK 1920 192 :=
  span_append (start := 1920) (lenA := 128) (lenB := 64) degreeInterval1920x128 degreeInterval2048x64
theorem degreeChecked1920x192 : Span degreeCountOK 1920 192 := degreeInterval1920x192
end BinaryDeletion.Frozen.BD01
