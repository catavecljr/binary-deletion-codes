import FrozenBD01DegreesJoin0x1152
import FrozenBD01DegreesJoin1152x1152
import FrozenBD01DegreesJoin2304x1152
import FrozenBD01DegreesJoin3456x42

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeInterval0x2304 : Span degreeCountOK 0 2304 :=
  span_append (start := 0) (lenA := 1152) (lenB := 1152) degreeChecked0x1152 degreeChecked1152x1152
private theorem degreeInterval2304x1194 : Span degreeCountOK 2304 1194 :=
  span_append (start := 2304) (lenA := 1152) (lenB := 42) degreeChecked2304x1152 degreeChecked3456x42
private theorem degreeInterval0x3498 : Span degreeCountOK 0 3498 :=
  span_append (start := 0) (lenA := 2304) (lenB := 1194) degreeInterval0x2304 degreeInterval2304x1194
theorem degreeChecked0x3498 : Span degreeCountOK 0 3498 := degreeInterval0x3498
end BinaryDeletion.Frozen.BD01
