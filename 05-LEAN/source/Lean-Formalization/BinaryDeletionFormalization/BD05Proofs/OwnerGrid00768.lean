module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice00768 : BD01.scan tile 8 768 = true := by decide +kernel
private theorem slice00776 : BD01.scan tile 8 776 = true := by decide +kernel
private theorem slice00784 : BD01.scan tile 8 784 = true := by decide +kernel
private theorem slice00792 : BD01.scan tile 8 792 = true := by decide +kernel
private theorem slice00800 : BD01.scan tile 8 800 = true := by decide +kernel
private theorem slice00808 : BD01.scan tile 8 808 = true := by decide +kernel
private theorem slice00816 : BD01.scan tile 8 816 = true := by decide +kernel
private theorem slice00824 : BD01.scan tile 8 824 = true := by decide +kernel

theorem checkOwnerGrid00768 : BD01.scan tile 64 768 = true :=
  (@BD01.combine tile 32 32 768 (@BD01.combine tile 16 16 768 (@BD01.combine tile 8 8 768 slice00768 slice00776) (@BD01.combine tile 8 8 784 slice00784 slice00792)) (@BD01.combine tile 16 16 800 (@BD01.combine tile 8 8 800 slice00800 slice00808) (@BD01.combine tile 8 8 816 slice00816 slice00824)))

end BinaryDeletion.BD05
