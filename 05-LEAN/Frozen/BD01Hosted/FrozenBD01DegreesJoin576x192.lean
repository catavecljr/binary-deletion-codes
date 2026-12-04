import FrozenBD01Degrees00576
import FrozenBD01Degrees00608
import FrozenBD01Degrees00640
import FrozenBD01Degrees00672
import FrozenBD01Degrees00704
import FrozenBD01Degrees00736

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeInterval576x64 : Span degreeCountOK 576 64 :=
  span_append (start := 576) (lenA := 32) (lenB := 32) degreeBlock576 degreeBlock608
private theorem degreeInterval640x64 : Span degreeCountOK 640 64 :=
  span_append (start := 640) (lenA := 32) (lenB := 32) degreeBlock640 degreeBlock672
private theorem degreeInterval704x64 : Span degreeCountOK 704 64 :=
  span_append (start := 704) (lenA := 32) (lenB := 32) degreeBlock704 degreeBlock736
private theorem degreeInterval576x128 : Span degreeCountOK 576 128 :=
  span_append (start := 576) (lenA := 64) (lenB := 64) degreeInterval576x64 degreeInterval640x64
private theorem degreeInterval576x192 : Span degreeCountOK 576 192 :=
  span_append (start := 576) (lenA := 128) (lenB := 64) degreeInterval576x128 degreeInterval704x64
theorem degreeChecked576x192 : Span degreeCountOK 576 192 := degreeInterval576x192
end BinaryDeletion.Frozen.BD01
