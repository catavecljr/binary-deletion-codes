import FrozenBD01Degrees02304
import FrozenBD01Degrees02336
import FrozenBD01Degrees02368
import FrozenBD01Degrees02400
import FrozenBD01Degrees02432
import FrozenBD01Degrees02464

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeInterval2304x64 : Span degreeCountOK 2304 64 :=
  span_append (start := 2304) (lenA := 32) (lenB := 32) degreeBlock2304 degreeBlock2336
private theorem degreeInterval2368x64 : Span degreeCountOK 2368 64 :=
  span_append (start := 2368) (lenA := 32) (lenB := 32) degreeBlock2368 degreeBlock2400
private theorem degreeInterval2432x64 : Span degreeCountOK 2432 64 :=
  span_append (start := 2432) (lenA := 32) (lenB := 32) degreeBlock2432 degreeBlock2464
private theorem degreeInterval2304x128 : Span degreeCountOK 2304 128 :=
  span_append (start := 2304) (lenA := 64) (lenB := 64) degreeInterval2304x64 degreeInterval2368x64
private theorem degreeInterval2304x192 : Span degreeCountOK 2304 192 :=
  span_append (start := 2304) (lenA := 128) (lenB := 64) degreeInterval2304x128 degreeInterval2432x64
theorem degreeChecked2304x192 : Span degreeCountOK 2304 192 := degreeInterval2304x192
end BinaryDeletion.Frozen.BD01
