module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice05632 : BD01.scan tile 8 5632 = true := by decide +kernel
private theorem slice05640 : BD01.scan tile 8 5640 = true := by decide +kernel
private theorem slice05648 : BD01.scan tile 8 5648 = true := by decide +kernel
private theorem slice05656 : BD01.scan tile 8 5656 = true := by decide +kernel
private theorem slice05664 : BD01.scan tile 8 5664 = true := by decide +kernel
private theorem slice05672 : BD01.scan tile 8 5672 = true := by decide +kernel
private theorem slice05680 : BD01.scan tile 8 5680 = true := by decide +kernel
private theorem slice05688 : BD01.scan tile 8 5688 = true := by decide +kernel

theorem checkOwnerGrid05632 : BD01.scan tile 64 5632 = true :=
  (@BD01.combine tile 32 32 5632 (@BD01.combine tile 16 16 5632 (@BD01.combine tile 8 8 5632 slice05632 slice05640) (@BD01.combine tile 8 8 5648 slice05648 slice05656)) (@BD01.combine tile 16 16 5664 (@BD01.combine tile 8 8 5664 slice05664 slice05672) (@BD01.combine tile 8 8 5680 slice05680 slice05688)))

end BinaryDeletion.BD05
