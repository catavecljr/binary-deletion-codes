import FrozenBD01Degrees00384
import FrozenBD01Degrees00416
import FrozenBD01Degrees00448
import FrozenBD01Degrees00480
import FrozenBD01Degrees00512
import FrozenBD01Degrees00544

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeInterval384x64 : Span degreeCountOK 384 64 :=
  span_append (start := 384) (lenA := 32) (lenB := 32) degreeBlock384 degreeBlock416
private theorem degreeInterval448x64 : Span degreeCountOK 448 64 :=
  span_append (start := 448) (lenA := 32) (lenB := 32) degreeBlock448 degreeBlock480
private theorem degreeInterval512x64 : Span degreeCountOK 512 64 :=
  span_append (start := 512) (lenA := 32) (lenB := 32) degreeBlock512 degreeBlock544
private theorem degreeInterval384x128 : Span degreeCountOK 384 128 :=
  span_append (start := 384) (lenA := 64) (lenB := 64) degreeInterval384x64 degreeInterval448x64
private theorem degreeInterval384x192 : Span degreeCountOK 384 192 :=
  span_append (start := 384) (lenA := 128) (lenB := 64) degreeInterval384x128 degreeInterval512x64
theorem degreeChecked384x192 : Span degreeCountOK 384 192 := degreeInterval384x192
end BinaryDeletion.Frozen.BD01
