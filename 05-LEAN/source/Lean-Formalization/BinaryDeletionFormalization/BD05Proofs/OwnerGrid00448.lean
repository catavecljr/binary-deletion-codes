module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice00448 : BD01.scan tile 8 448 = true := by decide +kernel
private theorem slice00456 : BD01.scan tile 8 456 = true := by decide +kernel
private theorem slice00464 : BD01.scan tile 8 464 = true := by decide +kernel
private theorem slice00472 : BD01.scan tile 8 472 = true := by decide +kernel
private theorem slice00480 : BD01.scan tile 8 480 = true := by decide +kernel
private theorem slice00488 : BD01.scan tile 8 488 = true := by decide +kernel
private theorem slice00496 : BD01.scan tile 8 496 = true := by decide +kernel
private theorem slice00504 : BD01.scan tile 8 504 = true := by decide +kernel

theorem checkOwnerGrid00448 : BD01.scan tile 64 448 = true :=
  (@BD01.combine tile 32 32 448 (@BD01.combine tile 16 16 448 (@BD01.combine tile 8 8 448 slice00448 slice00456) (@BD01.combine tile 8 8 464 slice00464 slice00472)) (@BD01.combine tile 16 16 480 (@BD01.combine tile 8 8 480 slice00480 slice00488) (@BD01.combine tile 8 8 496 slice00496 slice00504)))

end BinaryDeletion.BD05
