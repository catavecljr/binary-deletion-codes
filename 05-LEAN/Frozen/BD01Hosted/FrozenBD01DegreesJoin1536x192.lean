import FrozenBD01Degrees01536
import FrozenBD01Degrees01568
import FrozenBD01Degrees01600
import FrozenBD01Degrees01632
import FrozenBD01Degrees01664
import FrozenBD01Degrees01696

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeInterval1536x64 : Span degreeCountOK 1536 64 :=
  span_append (start := 1536) (lenA := 32) (lenB := 32) degreeBlock1536 degreeBlock1568
private theorem degreeInterval1600x64 : Span degreeCountOK 1600 64 :=
  span_append (start := 1600) (lenA := 32) (lenB := 32) degreeBlock1600 degreeBlock1632
private theorem degreeInterval1664x64 : Span degreeCountOK 1664 64 :=
  span_append (start := 1664) (lenA := 32) (lenB := 32) degreeBlock1664 degreeBlock1696
private theorem degreeInterval1536x128 : Span degreeCountOK 1536 128 :=
  span_append (start := 1536) (lenA := 64) (lenB := 64) degreeInterval1536x64 degreeInterval1600x64
private theorem degreeInterval1536x192 : Span degreeCountOK 1536 192 :=
  span_append (start := 1536) (lenA := 128) (lenB := 64) degreeInterval1536x128 degreeInterval1664x64
theorem degreeChecked1536x192 : Span degreeCountOK 1536 192 := degreeInterval1536x192
end BinaryDeletion.Frozen.BD01
