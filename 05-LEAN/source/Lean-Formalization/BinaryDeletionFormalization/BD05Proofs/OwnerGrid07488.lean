module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice07488 : BD01.scan tile 8 7488 = true := by decide +kernel
private theorem slice07496 : BD01.scan tile 8 7496 = true := by decide +kernel
private theorem slice07504 : BD01.scan tile 8 7504 = true := by decide +kernel
private theorem slice07512 : BD01.scan tile 8 7512 = true := by decide +kernel
private theorem slice07520 : BD01.scan tile 8 7520 = true := by decide +kernel
private theorem slice07528 : BD01.scan tile 8 7528 = true := by decide +kernel
private theorem slice07536 : BD01.scan tile 8 7536 = true := by decide +kernel
private theorem slice07544 : BD01.scan tile 8 7544 = true := by decide +kernel

theorem checkOwnerGrid07488 : BD01.scan tile 64 7488 = true :=
  (@BD01.combine tile 32 32 7488 (@BD01.combine tile 16 16 7488 (@BD01.combine tile 8 8 7488 slice07488 slice07496) (@BD01.combine tile 8 8 7504 slice07504 slice07512)) (@BD01.combine tile 16 16 7520 (@BD01.combine tile 8 8 7520 slice07520 slice07528) (@BD01.combine tile 8 8 7536 slice07536 slice07544)))

end BinaryDeletion.BD05
