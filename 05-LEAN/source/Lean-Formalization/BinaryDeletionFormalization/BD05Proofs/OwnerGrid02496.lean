module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice02496 : BD01.scan tile 8 2496 = true := by decide +kernel
private theorem slice02504 : BD01.scan tile 8 2504 = true := by decide +kernel
private theorem slice02512 : BD01.scan tile 8 2512 = true := by decide +kernel
private theorem slice02520 : BD01.scan tile 8 2520 = true := by decide +kernel
private theorem slice02528 : BD01.scan tile 8 2528 = true := by decide +kernel
private theorem slice02536 : BD01.scan tile 8 2536 = true := by decide +kernel
private theorem slice02544 : BD01.scan tile 8 2544 = true := by decide +kernel
private theorem slice02552 : BD01.scan tile 8 2552 = true := by decide +kernel

theorem checkOwnerGrid02496 : BD01.scan tile 64 2496 = true :=
  (@BD01.combine tile 32 32 2496 (@BD01.combine tile 16 16 2496 (@BD01.combine tile 8 8 2496 slice02496 slice02504) (@BD01.combine tile 8 8 2512 slice02512 slice02520)) (@BD01.combine tile 16 16 2528 (@BD01.combine tile 8 8 2528 slice02528 slice02536) (@BD01.combine tile 8 8 2544 slice02544 slice02552)))

end BinaryDeletion.BD05
