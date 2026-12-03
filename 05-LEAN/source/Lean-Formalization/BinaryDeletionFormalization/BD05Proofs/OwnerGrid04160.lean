module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice04160 : BD01.scan tile 8 4160 = true := by decide +kernel
private theorem slice04168 : BD01.scan tile 8 4168 = true := by decide +kernel
private theorem slice04176 : BD01.scan tile 8 4176 = true := by decide +kernel
private theorem slice04184 : BD01.scan tile 8 4184 = true := by decide +kernel
private theorem slice04192 : BD01.scan tile 8 4192 = true := by decide +kernel
private theorem slice04200 : BD01.scan tile 8 4200 = true := by decide +kernel
private theorem slice04208 : BD01.scan tile 8 4208 = true := by decide +kernel
private theorem slice04216 : BD01.scan tile 8 4216 = true := by decide +kernel

theorem checkOwnerGrid04160 : BD01.scan tile 64 4160 = true :=
  (@BD01.combine tile 32 32 4160 (@BD01.combine tile 16 16 4160 (@BD01.combine tile 8 8 4160 slice04160 slice04168) (@BD01.combine tile 8 8 4176 slice04176 slice04184)) (@BD01.combine tile 16 16 4192 (@BD01.combine tile 8 8 4192 slice04192 slice04200) (@BD01.combine tile 8 8 4208 slice04208 slice04216)))

end BinaryDeletion.BD05
