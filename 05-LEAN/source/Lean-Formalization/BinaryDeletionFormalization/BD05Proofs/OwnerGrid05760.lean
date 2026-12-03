module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice05760 : BD01.scan tile 8 5760 = true := by decide +kernel
private theorem slice05768 : BD01.scan tile 8 5768 = true := by decide +kernel
private theorem slice05776 : BD01.scan tile 8 5776 = true := by decide +kernel
private theorem slice05784 : BD01.scan tile 8 5784 = true := by decide +kernel
private theorem slice05792 : BD01.scan tile 8 5792 = true := by decide +kernel
private theorem slice05800 : BD01.scan tile 8 5800 = true := by decide +kernel
private theorem slice05808 : BD01.scan tile 8 5808 = true := by decide +kernel
private theorem slice05816 : BD01.scan tile 8 5816 = true := by decide +kernel

theorem checkOwnerGrid05760 : BD01.scan tile 64 5760 = true :=
  (@BD01.combine tile 32 32 5760 (@BD01.combine tile 16 16 5760 (@BD01.combine tile 8 8 5760 slice05760 slice05768) (@BD01.combine tile 8 8 5776 slice05776 slice05784)) (@BD01.combine tile 16 16 5792 (@BD01.combine tile 8 8 5792 slice05792 slice05800) (@BD01.combine tile 8 8 5808 slice05808 slice05816)))

end BinaryDeletion.BD05
