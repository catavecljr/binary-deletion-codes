module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice07744 : BD01.scan tile 8 7744 = true := by decide +kernel
private theorem slice07752 : BD01.scan tile 8 7752 = true := by decide +kernel
private theorem slice07760 : BD01.scan tile 8 7760 = true := by decide +kernel
private theorem slice07768 : BD01.scan tile 8 7768 = true := by decide +kernel
private theorem slice07776 : BD01.scan tile 8 7776 = true := by decide +kernel
private theorem slice07784 : BD01.scan tile 8 7784 = true := by decide +kernel
private theorem slice07792 : BD01.scan tile 8 7792 = true := by decide +kernel
private theorem slice07800 : BD01.scan tile 8 7800 = true := by decide +kernel

theorem checkOwnerGrid07744 : BD01.scan tile 64 7744 = true :=
  (@BD01.combine tile 32 32 7744 (@BD01.combine tile 16 16 7744 (@BD01.combine tile 8 8 7744 slice07744 slice07752) (@BD01.combine tile 8 8 7760 slice07760 slice07768)) (@BD01.combine tile 16 16 7776 (@BD01.combine tile 8 8 7776 slice07776 slice07784) (@BD01.combine tile 8 8 7792 slice07792 slice07800)))

end BinaryDeletion.BD05
