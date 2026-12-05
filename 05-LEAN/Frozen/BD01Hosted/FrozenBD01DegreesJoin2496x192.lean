import FrozenBD01Degrees02496
import FrozenBD01Degrees02528
import FrozenBD01Degrees02560
import FrozenBD01Degrees02592
import FrozenBD01Degrees02624
import FrozenBD01Degrees02656

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeInterval2496x64 : Span degreeCountOK 2496 64 :=
  span_append (start := 2496) (lenA := 32) (lenB := 32) degreeBlock2496 degreeBlock2528
private theorem degreeInterval2560x64 : Span degreeCountOK 2560 64 :=
  span_append (start := 2560) (lenA := 32) (lenB := 32) degreeBlock2560 degreeBlock2592
private theorem degreeInterval2624x64 : Span degreeCountOK 2624 64 :=
  span_append (start := 2624) (lenA := 32) (lenB := 32) degreeBlock2624 degreeBlock2656
private theorem degreeInterval2496x128 : Span degreeCountOK 2496 128 :=
  span_append (start := 2496) (lenA := 64) (lenB := 64) degreeInterval2496x64 degreeInterval2560x64
private theorem degreeInterval2496x192 : Span degreeCountOK 2496 192 :=
  span_append (start := 2496) (lenA := 128) (lenB := 64) degreeInterval2496x128 degreeInterval2624x64
theorem degreeChecked2496x192 : Span degreeCountOK 2496 192 := degreeInterval2496x192
end BinaryDeletion.Frozen.BD01
