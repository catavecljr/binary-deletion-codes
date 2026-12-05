import FrozenBD01DegreesJoin0x192
import FrozenBD01DegreesJoin192x192
import FrozenBD01DegreesJoin384x192
import FrozenBD01DegreesJoin576x192
import FrozenBD01DegreesJoin768x192
import FrozenBD01DegreesJoin960x192

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeInterval0x384 : Span degreeCountOK 0 384 :=
  span_append (start := 0) (lenA := 192) (lenB := 192) degreeChecked0x192 degreeChecked192x192
private theorem degreeInterval384x384 : Span degreeCountOK 384 384 :=
  span_append (start := 384) (lenA := 192) (lenB := 192) degreeChecked384x192 degreeChecked576x192
private theorem degreeInterval768x384 : Span degreeCountOK 768 384 :=
  span_append (start := 768) (lenA := 192) (lenB := 192) degreeChecked768x192 degreeChecked960x192
private theorem degreeInterval0x768 : Span degreeCountOK 0 768 :=
  span_append (start := 0) (lenA := 384) (lenB := 384) degreeInterval0x384 degreeInterval384x384
private theorem degreeInterval0x1152 : Span degreeCountOK 0 1152 :=
  span_append (start := 0) (lenA := 768) (lenB := 384) degreeInterval0x768 degreeInterval768x384
theorem degreeChecked0x1152 : Span degreeCountOK 0 1152 := degreeInterval0x1152
end BinaryDeletion.Frozen.BD01
