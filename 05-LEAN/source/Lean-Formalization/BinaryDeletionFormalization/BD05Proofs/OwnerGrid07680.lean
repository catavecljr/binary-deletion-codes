module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice07680 : BD01.scan tile 8 7680 = true := by decide +kernel
private theorem slice07688 : BD01.scan tile 8 7688 = true := by decide +kernel
private theorem slice07696 : BD01.scan tile 8 7696 = true := by decide +kernel
private theorem slice07704 : BD01.scan tile 8 7704 = true := by decide +kernel
private theorem slice07712 : BD01.scan tile 8 7712 = true := by decide +kernel
private theorem slice07720 : BD01.scan tile 8 7720 = true := by decide +kernel
private theorem slice07728 : BD01.scan tile 8 7728 = true := by decide +kernel
private theorem slice07736 : BD01.scan tile 8 7736 = true := by decide +kernel

theorem checkOwnerGrid07680 : BD01.scan tile 64 7680 = true :=
  (@BD01.combine tile 32 32 7680 (@BD01.combine tile 16 16 7680 (@BD01.combine tile 8 8 7680 slice07680 slice07688) (@BD01.combine tile 8 8 7696 slice07696 slice07704)) (@BD01.combine tile 16 16 7712 (@BD01.combine tile 8 8 7712 slice07712 slice07720) (@BD01.combine tile 8 8 7728 slice07728 slice07736)))

end BinaryDeletion.BD05
