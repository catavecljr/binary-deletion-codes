import FrozenBD01Degrees00768
import FrozenBD01Degrees00800
import FrozenBD01Degrees00832
import FrozenBD01Degrees00864
import FrozenBD01Degrees00896
import FrozenBD01Degrees00928

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeInterval768x64 : Span degreeCountOK 768 64 :=
  span_append (start := 768) (lenA := 32) (lenB := 32) degreeBlock768 degreeBlock800
private theorem degreeInterval832x64 : Span degreeCountOK 832 64 :=
  span_append (start := 832) (lenA := 32) (lenB := 32) degreeBlock832 degreeBlock864
private theorem degreeInterval896x64 : Span degreeCountOK 896 64 :=
  span_append (start := 896) (lenA := 32) (lenB := 32) degreeBlock896 degreeBlock928
private theorem degreeInterval768x128 : Span degreeCountOK 768 128 :=
  span_append (start := 768) (lenA := 64) (lenB := 64) degreeInterval768x64 degreeInterval832x64
private theorem degreeInterval768x192 : Span degreeCountOK 768 192 :=
  span_append (start := 768) (lenA := 128) (lenB := 64) degreeInterval768x128 degreeInterval896x64
theorem degreeChecked768x192 : Span degreeCountOK 768 192 := degreeInterval768x192
end BinaryDeletion.Frozen.BD01
