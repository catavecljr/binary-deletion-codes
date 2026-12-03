module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice03776 : BD01.scan tile 8 3776 = true := by decide +kernel
private theorem slice03784 : BD01.scan tile 8 3784 = true := by decide +kernel
private theorem slice03792 : BD01.scan tile 8 3792 = true := by decide +kernel
private theorem slice03800 : BD01.scan tile 8 3800 = true := by decide +kernel
private theorem slice03808 : BD01.scan tile 8 3808 = true := by decide +kernel
private theorem slice03816 : BD01.scan tile 8 3816 = true := by decide +kernel
private theorem slice03824 : BD01.scan tile 8 3824 = true := by decide +kernel
private theorem slice03832 : BD01.scan tile 8 3832 = true := by decide +kernel

theorem checkOwnerGrid03776 : BD01.scan tile 64 3776 = true :=
  (@BD01.combine tile 32 32 3776 (@BD01.combine tile 16 16 3776 (@BD01.combine tile 8 8 3776 slice03776 slice03784) (@BD01.combine tile 8 8 3792 slice03792 slice03800)) (@BD01.combine tile 16 16 3808 (@BD01.combine tile 8 8 3808 slice03808 slice03816) (@BD01.combine tile 8 8 3824 slice03824 slice03832)))

end BinaryDeletion.BD05
