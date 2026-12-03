module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice00640 : BD01.scan tile 8 640 = true := by decide +kernel
private theorem slice00648 : BD01.scan tile 8 648 = true := by decide +kernel
private theorem slice00656 : BD01.scan tile 8 656 = true := by decide +kernel
private theorem slice00664 : BD01.scan tile 8 664 = true := by decide +kernel
private theorem slice00672 : BD01.scan tile 8 672 = true := by decide +kernel
private theorem slice00680 : BD01.scan tile 8 680 = true := by decide +kernel
private theorem slice00688 : BD01.scan tile 8 688 = true := by decide +kernel
private theorem slice00696 : BD01.scan tile 8 696 = true := by decide +kernel

theorem checkOwnerGrid00640 : BD01.scan tile 64 640 = true :=
  (@BD01.combine tile 32 32 640 (@BD01.combine tile 16 16 640 (@BD01.combine tile 8 8 640 slice00640 slice00648) (@BD01.combine tile 8 8 656 slice00656 slice00664)) (@BD01.combine tile 16 16 672 (@BD01.combine tile 8 8 672 slice00672 slice00680) (@BD01.combine tile 8 8 688 slice00688 slice00696)))

end BinaryDeletion.BD05
