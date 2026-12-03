module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice02432 : BD01.scan tile 8 2432 = true := by decide +kernel
private theorem slice02440 : BD01.scan tile 8 2440 = true := by decide +kernel
private theorem slice02448 : BD01.scan tile 8 2448 = true := by decide +kernel
private theorem slice02456 : BD01.scan tile 8 2456 = true := by decide +kernel
private theorem slice02464 : BD01.scan tile 8 2464 = true := by decide +kernel
private theorem slice02472 : BD01.scan tile 8 2472 = true := by decide +kernel
private theorem slice02480 : BD01.scan tile 8 2480 = true := by decide +kernel
private theorem slice02488 : BD01.scan tile 8 2488 = true := by decide +kernel

theorem checkOwnerGrid02432 : BD01.scan tile 64 2432 = true :=
  (@BD01.combine tile 32 32 2432 (@BD01.combine tile 16 16 2432 (@BD01.combine tile 8 8 2432 slice02432 slice02440) (@BD01.combine tile 8 8 2448 slice02448 slice02456)) (@BD01.combine tile 16 16 2464 (@BD01.combine tile 8 8 2464 slice02464 slice02472) (@BD01.combine tile 8 8 2480 slice02480 slice02488)))

end BinaryDeletion.BD05
