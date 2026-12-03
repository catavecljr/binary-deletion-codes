module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice02560 : BD01.scan tile 8 2560 = true := by decide +kernel
private theorem slice02568 : BD01.scan tile 8 2568 = true := by decide +kernel
private theorem slice02576 : BD01.scan tile 8 2576 = true := by decide +kernel
private theorem slice02584 : BD01.scan tile 8 2584 = true := by decide +kernel
private theorem slice02592 : BD01.scan tile 8 2592 = true := by decide +kernel
private theorem slice02600 : BD01.scan tile 8 2600 = true := by decide +kernel
private theorem slice02608 : BD01.scan tile 8 2608 = true := by decide +kernel
private theorem slice02616 : BD01.scan tile 8 2616 = true := by decide +kernel

theorem checkOwnerGrid02560 : BD01.scan tile 64 2560 = true :=
  (@BD01.combine tile 32 32 2560 (@BD01.combine tile 16 16 2560 (@BD01.combine tile 8 8 2560 slice02560 slice02568) (@BD01.combine tile 8 8 2576 slice02576 slice02584)) (@BD01.combine tile 16 16 2592 (@BD01.combine tile 8 8 2592 slice02592 slice02600) (@BD01.combine tile 8 8 2608 slice02608 slice02616)))

end BinaryDeletion.BD05
