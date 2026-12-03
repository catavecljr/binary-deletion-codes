module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice05568 : BD01.scan tile 8 5568 = true := by decide +kernel
private theorem slice05576 : BD01.scan tile 8 5576 = true := by decide +kernel
private theorem slice05584 : BD01.scan tile 8 5584 = true := by decide +kernel
private theorem slice05592 : BD01.scan tile 8 5592 = true := by decide +kernel
private theorem slice05600 : BD01.scan tile 8 5600 = true := by decide +kernel
private theorem slice05608 : BD01.scan tile 8 5608 = true := by decide +kernel
private theorem slice05616 : BD01.scan tile 8 5616 = true := by decide +kernel
private theorem slice05624 : BD01.scan tile 8 5624 = true := by decide +kernel

theorem checkOwnerGrid05568 : BD01.scan tile 64 5568 = true :=
  (@BD01.combine tile 32 32 5568 (@BD01.combine tile 16 16 5568 (@BD01.combine tile 8 8 5568 slice05568 slice05576) (@BD01.combine tile 8 8 5584 slice05584 slice05592)) (@BD01.combine tile 16 16 5600 (@BD01.combine tile 8 8 5600 slice05600 slice05608) (@BD01.combine tile 8 8 5616 slice05616 slice05624)))

end BinaryDeletion.BD05
