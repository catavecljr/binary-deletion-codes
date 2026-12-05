import FrozenBD01Degrees01728
import FrozenBD01Degrees01760
import FrozenBD01Degrees01792
import FrozenBD01Degrees01824
import FrozenBD01Degrees01856
import FrozenBD01Degrees01888

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeInterval1728x64 : Span degreeCountOK 1728 64 :=
  span_append (start := 1728) (lenA := 32) (lenB := 32) degreeBlock1728 degreeBlock1760
private theorem degreeInterval1792x64 : Span degreeCountOK 1792 64 :=
  span_append (start := 1792) (lenA := 32) (lenB := 32) degreeBlock1792 degreeBlock1824
private theorem degreeInterval1856x64 : Span degreeCountOK 1856 64 :=
  span_append (start := 1856) (lenA := 32) (lenB := 32) degreeBlock1856 degreeBlock1888
private theorem degreeInterval1728x128 : Span degreeCountOK 1728 128 :=
  span_append (start := 1728) (lenA := 64) (lenB := 64) degreeInterval1728x64 degreeInterval1792x64
private theorem degreeInterval1728x192 : Span degreeCountOK 1728 192 :=
  span_append (start := 1728) (lenA := 128) (lenB := 64) degreeInterval1728x128 degreeInterval1856x64
theorem degreeChecked1728x192 : Span degreeCountOK 1728 192 := degreeInterval1728x192
end BinaryDeletion.Frozen.BD01
