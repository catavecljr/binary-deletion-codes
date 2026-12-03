module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice06528 : BD01.scan tile 8 6528 = true := by decide +kernel
private theorem slice06536 : BD01.scan tile 8 6536 = true := by decide +kernel
private theorem slice06544 : BD01.scan tile 8 6544 = true := by decide +kernel
private theorem slice06552 : BD01.scan tile 8 6552 = true := by decide +kernel
private theorem slice06560 : BD01.scan tile 8 6560 = true := by decide +kernel
private theorem slice06568 : BD01.scan tile 8 6568 = true := by decide +kernel
private theorem slice06576 : BD01.scan tile 8 6576 = true := by decide +kernel
private theorem slice06584 : BD01.scan tile 8 6584 = true := by decide +kernel

theorem checkOwnerGrid06528 : BD01.scan tile 64 6528 = true :=
  (@BD01.combine tile 32 32 6528 (@BD01.combine tile 16 16 6528 (@BD01.combine tile 8 8 6528 slice06528 slice06536) (@BD01.combine tile 8 8 6544 slice06544 slice06552)) (@BD01.combine tile 16 16 6560 (@BD01.combine tile 8 8 6560 slice06560 slice06568) (@BD01.combine tile 8 8 6576 slice06576 slice06584)))

end BinaryDeletion.BD05
