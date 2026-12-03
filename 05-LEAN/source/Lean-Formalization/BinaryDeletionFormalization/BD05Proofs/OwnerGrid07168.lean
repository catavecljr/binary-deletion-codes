module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice07168 : BD01.scan tile 8 7168 = true := by decide +kernel
private theorem slice07176 : BD01.scan tile 8 7176 = true := by decide +kernel
private theorem slice07184 : BD01.scan tile 8 7184 = true := by decide +kernel
private theorem slice07192 : BD01.scan tile 8 7192 = true := by decide +kernel
private theorem slice07200 : BD01.scan tile 8 7200 = true := by decide +kernel
private theorem slice07208 : BD01.scan tile 8 7208 = true := by decide +kernel
private theorem slice07216 : BD01.scan tile 8 7216 = true := by decide +kernel
private theorem slice07224 : BD01.scan tile 8 7224 = true := by decide +kernel

theorem checkOwnerGrid07168 : BD01.scan tile 64 7168 = true :=
  (@BD01.combine tile 32 32 7168 (@BD01.combine tile 16 16 7168 (@BD01.combine tile 8 8 7168 slice07168 slice07176) (@BD01.combine tile 8 8 7184 slice07184 slice07192)) (@BD01.combine tile 16 16 7200 (@BD01.combine tile 8 8 7200 slice07200 slice07208) (@BD01.combine tile 8 8 7216 slice07216 slice07224)))

end BinaryDeletion.BD05
