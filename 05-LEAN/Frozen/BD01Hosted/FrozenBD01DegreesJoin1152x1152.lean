import FrozenBD01DegreesJoin1152x192
import FrozenBD01DegreesJoin1344x192
import FrozenBD01DegreesJoin1536x192
import FrozenBD01DegreesJoin1728x192
import FrozenBD01DegreesJoin1920x192
import FrozenBD01DegreesJoin2112x192

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeInterval1152x384 : Span degreeCountOK 1152 384 :=
  span_append (start := 1152) (lenA := 192) (lenB := 192) degreeChecked1152x192 degreeChecked1344x192
private theorem degreeInterval1536x384 : Span degreeCountOK 1536 384 :=
  span_append (start := 1536) (lenA := 192) (lenB := 192) degreeChecked1536x192 degreeChecked1728x192
private theorem degreeInterval1920x384 : Span degreeCountOK 1920 384 :=
  span_append (start := 1920) (lenA := 192) (lenB := 192) degreeChecked1920x192 degreeChecked2112x192
private theorem degreeInterval1152x768 : Span degreeCountOK 1152 768 :=
  span_append (start := 1152) (lenA := 384) (lenB := 384) degreeInterval1152x384 degreeInterval1536x384
private theorem degreeInterval1152x1152 : Span degreeCountOK 1152 1152 :=
  span_append (start := 1152) (lenA := 768) (lenB := 384) degreeInterval1152x768 degreeInterval1920x384
theorem degreeChecked1152x1152 : Span degreeCountOK 1152 1152 := degreeInterval1152x1152
end BinaryDeletion.Frozen.BD01
