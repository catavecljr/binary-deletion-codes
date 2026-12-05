import FrozenBD01DegreesJoin2304x192
import FrozenBD01DegreesJoin2496x192
import FrozenBD01DegreesJoin2688x192
import FrozenBD01DegreesJoin2880x192
import FrozenBD01DegreesJoin3072x192
import FrozenBD01DegreesJoin3264x192

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeInterval2304x384 : Span degreeCountOK 2304 384 :=
  span_append (start := 2304) (lenA := 192) (lenB := 192) degreeChecked2304x192 degreeChecked2496x192
private theorem degreeInterval2688x384 : Span degreeCountOK 2688 384 :=
  span_append (start := 2688) (lenA := 192) (lenB := 192) degreeChecked2688x192 degreeChecked2880x192
private theorem degreeInterval3072x384 : Span degreeCountOK 3072 384 :=
  span_append (start := 3072) (lenA := 192) (lenB := 192) degreeChecked3072x192 degreeChecked3264x192
private theorem degreeInterval2304x768 : Span degreeCountOK 2304 768 :=
  span_append (start := 2304) (lenA := 384) (lenB := 384) degreeInterval2304x384 degreeInterval2688x384
private theorem degreeInterval2304x1152 : Span degreeCountOK 2304 1152 :=
  span_append (start := 2304) (lenA := 768) (lenB := 384) degreeInterval2304x768 degreeInterval3072x384
theorem degreeChecked2304x1152 : Span degreeCountOK 2304 1152 := degreeInterval2304x1152
end BinaryDeletion.Frozen.BD01
