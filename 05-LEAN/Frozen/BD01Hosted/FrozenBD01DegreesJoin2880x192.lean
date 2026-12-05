import FrozenBD01Degrees02880
import FrozenBD01Degrees02912
import FrozenBD01Degrees02944
import FrozenBD01Degrees02976
import FrozenBD01Degrees03008
import FrozenBD01Degrees03040

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeInterval2880x64 : Span degreeCountOK 2880 64 :=
  span_append (start := 2880) (lenA := 32) (lenB := 32) degreeBlock2880 degreeBlock2912
private theorem degreeInterval2944x64 : Span degreeCountOK 2944 64 :=
  span_append (start := 2944) (lenA := 32) (lenB := 32) degreeBlock2944 degreeBlock2976
private theorem degreeInterval3008x64 : Span degreeCountOK 3008 64 :=
  span_append (start := 3008) (lenA := 32) (lenB := 32) degreeBlock3008 degreeBlock3040
private theorem degreeInterval2880x128 : Span degreeCountOK 2880 128 :=
  span_append (start := 2880) (lenA := 64) (lenB := 64) degreeInterval2880x64 degreeInterval2944x64
private theorem degreeInterval2880x192 : Span degreeCountOK 2880 192 :=
  span_append (start := 2880) (lenA := 128) (lenB := 64) degreeInterval2880x128 degreeInterval3008x64
theorem degreeChecked2880x192 : Span degreeCountOK 2880 192 := degreeInterval2880x192
end BinaryDeletion.Frozen.BD01
