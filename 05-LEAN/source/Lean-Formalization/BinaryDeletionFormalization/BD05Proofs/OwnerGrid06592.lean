module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice06592 : BD01.scan tile 8 6592 = true := by decide +kernel
private theorem slice06600 : BD01.scan tile 8 6600 = true := by decide +kernel
private theorem slice06608 : BD01.scan tile 8 6608 = true := by decide +kernel
private theorem slice06616 : BD01.scan tile 8 6616 = true := by decide +kernel
private theorem slice06624 : BD01.scan tile 8 6624 = true := by decide +kernel
private theorem slice06632 : BD01.scan tile 8 6632 = true := by decide +kernel
private theorem slice06640 : BD01.scan tile 8 6640 = true := by decide +kernel
private theorem slice06648 : BD01.scan tile 8 6648 = true := by decide +kernel

theorem checkOwnerGrid06592 : BD01.scan tile 64 6592 = true :=
  (@BD01.combine tile 32 32 6592 (@BD01.combine tile 16 16 6592 (@BD01.combine tile 8 8 6592 slice06592 slice06600) (@BD01.combine tile 8 8 6608 slice06608 slice06616)) (@BD01.combine tile 16 16 6624 (@BD01.combine tile 8 8 6624 slice06624 slice06632) (@BD01.combine tile 8 8 6640 slice06640 slice06648)))

end BinaryDeletion.BD05
