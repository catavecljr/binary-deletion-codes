module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice04736 : BD01.scan tile 8 4736 = true := by decide +kernel
private theorem slice04744 : BD01.scan tile 8 4744 = true := by decide +kernel
private theorem slice04752 : BD01.scan tile 8 4752 = true := by decide +kernel
private theorem slice04760 : BD01.scan tile 8 4760 = true := by decide +kernel
private theorem slice04768 : BD01.scan tile 8 4768 = true := by decide +kernel
private theorem slice04776 : BD01.scan tile 8 4776 = true := by decide +kernel
private theorem slice04784 : BD01.scan tile 8 4784 = true := by decide +kernel
private theorem slice04792 : BD01.scan tile 8 4792 = true := by decide +kernel

theorem checkOwnerGrid04736 : BD01.scan tile 64 4736 = true :=
  (@BD01.combine tile 32 32 4736 (@BD01.combine tile 16 16 4736 (@BD01.combine tile 8 8 4736 slice04736 slice04744) (@BD01.combine tile 8 8 4752 slice04752 slice04760)) (@BD01.combine tile 16 16 4768 (@BD01.combine tile 8 8 4768 slice04768 slice04776) (@BD01.combine tile 8 8 4784 slice04784 slice04792)))

end BinaryDeletion.BD05
