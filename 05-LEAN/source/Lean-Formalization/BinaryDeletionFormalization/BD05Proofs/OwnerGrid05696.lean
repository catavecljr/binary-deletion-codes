module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice05696 : BD01.scan tile 8 5696 = true := by decide +kernel
private theorem slice05704 : BD01.scan tile 8 5704 = true := by decide +kernel
private theorem slice05712 : BD01.scan tile 8 5712 = true := by decide +kernel
private theorem slice05720 : BD01.scan tile 8 5720 = true := by decide +kernel
private theorem slice05728 : BD01.scan tile 8 5728 = true := by decide +kernel
private theorem slice05736 : BD01.scan tile 8 5736 = true := by decide +kernel
private theorem slice05744 : BD01.scan tile 8 5744 = true := by decide +kernel
private theorem slice05752 : BD01.scan tile 8 5752 = true := by decide +kernel

theorem checkOwnerGrid05696 : BD01.scan tile 64 5696 = true :=
  (@BD01.combine tile 32 32 5696 (@BD01.combine tile 16 16 5696 (@BD01.combine tile 8 8 5696 slice05696 slice05704) (@BD01.combine tile 8 8 5712 slice05712 slice05720)) (@BD01.combine tile 16 16 5728 (@BD01.combine tile 8 8 5728 slice05728 slice05736) (@BD01.combine tile 8 8 5744 slice05744 slice05752)))

end BinaryDeletion.BD05
