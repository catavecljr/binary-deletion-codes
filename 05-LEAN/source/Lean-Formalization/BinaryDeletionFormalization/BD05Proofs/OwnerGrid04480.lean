module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice04480 : BD01.scan tile 8 4480 = true := by decide +kernel
private theorem slice04488 : BD01.scan tile 8 4488 = true := by decide +kernel
private theorem slice04496 : BD01.scan tile 8 4496 = true := by decide +kernel
private theorem slice04504 : BD01.scan tile 8 4504 = true := by decide +kernel
private theorem slice04512 : BD01.scan tile 8 4512 = true := by decide +kernel
private theorem slice04520 : BD01.scan tile 8 4520 = true := by decide +kernel
private theorem slice04528 : BD01.scan tile 8 4528 = true := by decide +kernel
private theorem slice04536 : BD01.scan tile 8 4536 = true := by decide +kernel

theorem checkOwnerGrid04480 : BD01.scan tile 64 4480 = true :=
  (@BD01.combine tile 32 32 4480 (@BD01.combine tile 16 16 4480 (@BD01.combine tile 8 8 4480 slice04480 slice04488) (@BD01.combine tile 8 8 4496 slice04496 slice04504)) (@BD01.combine tile 16 16 4512 (@BD01.combine tile 8 8 4512 slice04512 slice04520) (@BD01.combine tile 8 8 4528 slice04528 slice04536)))

end BinaryDeletion.BD05
