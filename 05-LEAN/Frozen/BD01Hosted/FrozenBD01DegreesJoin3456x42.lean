import FrozenBD01Degrees03456
import FrozenBD01Degrees03488

namespace BinaryDeletion.Frozen.BD01
open BinaryDeletion.Frozen.Coverage
set_option maxRecDepth 130000
set_option maxHeartbeats 0
private theorem degreeInterval3456x42 : Span degreeCountOK 3456 42 :=
  span_append (start := 3456) (lenA := 32) (lenB := 10) degreeBlock3456 degreeBlock3488
theorem degreeChecked3456x42 : Span degreeCountOK 3456 42 := degreeInterval3456x42
end BinaryDeletion.Frozen.BD01
