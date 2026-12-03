module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice06784 : BD01.scan tile 8 6784 = true := by decide +kernel
private theorem slice06792 : BD01.scan tile 8 6792 = true := by decide +kernel
private theorem slice06800 : BD01.scan tile 8 6800 = true := by decide +kernel
private theorem slice06808 : BD01.scan tile 8 6808 = true := by decide +kernel
private theorem slice06816 : BD01.scan tile 8 6816 = true := by decide +kernel
private theorem slice06824 : BD01.scan tile 8 6824 = true := by decide +kernel
private theorem slice06832 : BD01.scan tile 8 6832 = true := by decide +kernel
private theorem slice06840 : BD01.scan tile 8 6840 = true := by decide +kernel

theorem checkOwnerGrid06784 : BD01.scan tile 64 6784 = true :=
  (@BD01.combine tile 32 32 6784 (@BD01.combine tile 16 16 6784 (@BD01.combine tile 8 8 6784 slice06784 slice06792) (@BD01.combine tile 8 8 6800 slice06800 slice06808)) (@BD01.combine tile 16 16 6816 (@BD01.combine tile 8 8 6816 slice06816 slice06824) (@BD01.combine tile 8 8 6832 slice06832 slice06840)))

end BinaryDeletion.BD05
