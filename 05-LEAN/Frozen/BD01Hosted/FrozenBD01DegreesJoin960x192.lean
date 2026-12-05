import FrozenBD01Degrees00960
import FrozenBD01Degrees00992
import FrozenBD01Degrees01024
import FrozenBD01Degrees01056
import FrozenBD01Degrees01088
import FrozenBD01Degrees01120

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeInterval960x64 : Span degreeCountOK 960 64 :=
  span_append (start := 960) (lenA := 32) (lenB := 32) degreeBlock960 degreeBlock992
private theorem degreeInterval1024x64 : Span degreeCountOK 1024 64 :=
  span_append (start := 1024) (lenA := 32) (lenB := 32) degreeBlock1024 degreeBlock1056
private theorem degreeInterval1088x64 : Span degreeCountOK 1088 64 :=
  span_append (start := 1088) (lenA := 32) (lenB := 32) degreeBlock1088 degreeBlock1120
private theorem degreeInterval960x128 : Span degreeCountOK 960 128 :=
  span_append (start := 960) (lenA := 64) (lenB := 64) degreeInterval960x64 degreeInterval1024x64
private theorem degreeInterval960x192 : Span degreeCountOK 960 192 :=
  span_append (start := 960) (lenA := 128) (lenB := 64) degreeInterval960x128 degreeInterval1088x64
theorem degreeChecked960x192 : Span degreeCountOK 960 192 := degreeInterval960x192
end BinaryDeletion.Frozen.BD01
