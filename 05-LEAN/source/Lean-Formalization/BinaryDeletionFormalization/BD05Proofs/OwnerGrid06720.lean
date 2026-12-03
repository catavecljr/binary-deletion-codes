module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice06720 : BD01.scan tile 8 6720 = true := by decide +kernel
private theorem slice06728 : BD01.scan tile 8 6728 = true := by decide +kernel
private theorem slice06736 : BD01.scan tile 8 6736 = true := by decide +kernel
private theorem slice06744 : BD01.scan tile 8 6744 = true := by decide +kernel
private theorem slice06752 : BD01.scan tile 8 6752 = true := by decide +kernel
private theorem slice06760 : BD01.scan tile 8 6760 = true := by decide +kernel
private theorem slice06768 : BD01.scan tile 8 6768 = true := by decide +kernel
private theorem slice06776 : BD01.scan tile 8 6776 = true := by decide +kernel

theorem checkOwnerGrid06720 : BD01.scan tile 64 6720 = true :=
  (@BD01.combine tile 32 32 6720 (@BD01.combine tile 16 16 6720 (@BD01.combine tile 8 8 6720 slice06720 slice06728) (@BD01.combine tile 8 8 6736 slice06736 slice06744)) (@BD01.combine tile 16 16 6752 (@BD01.combine tile 8 8 6752 slice06752 slice06760) (@BD01.combine tile 8 8 6768 slice06768 slice06776)))

end BinaryDeletion.BD05
