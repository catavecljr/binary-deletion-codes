import FrozenBD01Degrees01344
import FrozenBD01Degrees01376
import FrozenBD01Degrees01408
import FrozenBD01Degrees01440
import FrozenBD01Degrees01472
import FrozenBD01Degrees01504

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeInterval1344x64 : Span degreeCountOK 1344 64 :=
  span_append (start := 1344) (lenA := 32) (lenB := 32) degreeBlock1344 degreeBlock1376
private theorem degreeInterval1408x64 : Span degreeCountOK 1408 64 :=
  span_append (start := 1408) (lenA := 32) (lenB := 32) degreeBlock1408 degreeBlock1440
private theorem degreeInterval1472x64 : Span degreeCountOK 1472 64 :=
  span_append (start := 1472) (lenA := 32) (lenB := 32) degreeBlock1472 degreeBlock1504
private theorem degreeInterval1344x128 : Span degreeCountOK 1344 128 :=
  span_append (start := 1344) (lenA := 64) (lenB := 64) degreeInterval1344x64 degreeInterval1408x64
private theorem degreeInterval1344x192 : Span degreeCountOK 1344 192 :=
  span_append (start := 1344) (lenA := 128) (lenB := 64) degreeInterval1344x128 degreeInterval1472x64
theorem degreeChecked1344x192 : Span degreeCountOK 1344 192 := degreeInterval1344x192
end BinaryDeletion.Frozen.BD01
