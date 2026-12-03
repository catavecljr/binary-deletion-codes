module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice03584 : BD01.scan tile 8 3584 = true := by decide +kernel
private theorem slice03592 : BD01.scan tile 8 3592 = true := by decide +kernel
private theorem slice03600 : BD01.scan tile 8 3600 = true := by decide +kernel
private theorem slice03608 : BD01.scan tile 8 3608 = true := by decide +kernel
private theorem slice03616 : BD01.scan tile 8 3616 = true := by decide +kernel
private theorem slice03624 : BD01.scan tile 8 3624 = true := by decide +kernel
private theorem slice03632 : BD01.scan tile 8 3632 = true := by decide +kernel
private theorem slice03640 : BD01.scan tile 8 3640 = true := by decide +kernel

theorem checkOwnerGrid03584 : BD01.scan tile 64 3584 = true :=
  (@BD01.combine tile 32 32 3584 (@BD01.combine tile 16 16 3584 (@BD01.combine tile 8 8 3584 slice03584 slice03592) (@BD01.combine tile 8 8 3600 slice03600 slice03608)) (@BD01.combine tile 16 16 3616 (@BD01.combine tile 8 8 3616 slice03616 slice03624) (@BD01.combine tile 8 8 3632 slice03632 slice03640)))

end BinaryDeletion.BD05
