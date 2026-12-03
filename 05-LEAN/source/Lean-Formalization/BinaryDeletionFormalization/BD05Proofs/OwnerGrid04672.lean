module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice04672 : BD01.scan tile 8 4672 = true := by decide +kernel
private theorem slice04680 : BD01.scan tile 8 4680 = true := by decide +kernel
private theorem slice04688 : BD01.scan tile 8 4688 = true := by decide +kernel
private theorem slice04696 : BD01.scan tile 8 4696 = true := by decide +kernel
private theorem slice04704 : BD01.scan tile 8 4704 = true := by decide +kernel
private theorem slice04712 : BD01.scan tile 8 4712 = true := by decide +kernel
private theorem slice04720 : BD01.scan tile 8 4720 = true := by decide +kernel
private theorem slice04728 : BD01.scan tile 8 4728 = true := by decide +kernel

theorem checkOwnerGrid04672 : BD01.scan tile 64 4672 = true :=
  (@BD01.combine tile 32 32 4672 (@BD01.combine tile 16 16 4672 (@BD01.combine tile 8 8 4672 slice04672 slice04680) (@BD01.combine tile 8 8 4688 slice04688 slice04696)) (@BD01.combine tile 16 16 4704 (@BD01.combine tile 8 8 4704 slice04704 slice04712) (@BD01.combine tile 8 8 4720 slice04720 slice04728)))

end BinaryDeletion.BD05
