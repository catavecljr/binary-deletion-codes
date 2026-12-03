module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice04992 : BD01.scan tile 8 4992 = true := by decide +kernel
private theorem slice05000 : BD01.scan tile 8 5000 = true := by decide +kernel
private theorem slice05008 : BD01.scan tile 8 5008 = true := by decide +kernel
private theorem slice05016 : BD01.scan tile 8 5016 = true := by decide +kernel
private theorem slice05024 : BD01.scan tile 8 5024 = true := by decide +kernel
private theorem slice05032 : BD01.scan tile 8 5032 = true := by decide +kernel
private theorem slice05040 : BD01.scan tile 8 5040 = true := by decide +kernel
private theorem slice05048 : BD01.scan tile 8 5048 = true := by decide +kernel

theorem checkOwnerGrid04992 : BD01.scan tile 64 4992 = true :=
  (@BD01.combine tile 32 32 4992 (@BD01.combine tile 16 16 4992 (@BD01.combine tile 8 8 4992 slice04992 slice05000) (@BD01.combine tile 8 8 5008 slice05008 slice05016)) (@BD01.combine tile 16 16 5024 (@BD01.combine tile 8 8 5024 slice05024 slice05032) (@BD01.combine tile 8 8 5040 slice05040 slice05048)))

end BinaryDeletion.BD05
