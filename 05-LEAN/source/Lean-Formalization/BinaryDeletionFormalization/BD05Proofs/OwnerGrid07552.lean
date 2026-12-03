module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice07552 : BD01.scan tile 8 7552 = true := by decide +kernel
private theorem slice07560 : BD01.scan tile 8 7560 = true := by decide +kernel
private theorem slice07568 : BD01.scan tile 8 7568 = true := by decide +kernel
private theorem slice07576 : BD01.scan tile 8 7576 = true := by decide +kernel
private theorem slice07584 : BD01.scan tile 8 7584 = true := by decide +kernel
private theorem slice07592 : BD01.scan tile 8 7592 = true := by decide +kernel
private theorem slice07600 : BD01.scan tile 8 7600 = true := by decide +kernel
private theorem slice07608 : BD01.scan tile 8 7608 = true := by decide +kernel

theorem checkOwnerGrid07552 : BD01.scan tile 64 7552 = true :=
  (@BD01.combine tile 32 32 7552 (@BD01.combine tile 16 16 7552 (@BD01.combine tile 8 8 7552 slice07552 slice07560) (@BD01.combine tile 8 8 7568 slice07568 slice07576)) (@BD01.combine tile 16 16 7584 (@BD01.combine tile 8 8 7584 slice07584 slice07592) (@BD01.combine tile 8 8 7600 slice07600 slice07608)))

end BinaryDeletion.BD05
