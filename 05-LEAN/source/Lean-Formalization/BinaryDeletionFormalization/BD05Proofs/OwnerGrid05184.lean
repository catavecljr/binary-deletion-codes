module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice05184 : BD01.scan tile 8 5184 = true := by decide +kernel
private theorem slice05192 : BD01.scan tile 8 5192 = true := by decide +kernel
private theorem slice05200 : BD01.scan tile 8 5200 = true := by decide +kernel
private theorem slice05208 : BD01.scan tile 8 5208 = true := by decide +kernel
private theorem slice05216 : BD01.scan tile 8 5216 = true := by decide +kernel
private theorem slice05224 : BD01.scan tile 8 5224 = true := by decide +kernel
private theorem slice05232 : BD01.scan tile 8 5232 = true := by decide +kernel
private theorem slice05240 : BD01.scan tile 8 5240 = true := by decide +kernel

theorem checkOwnerGrid05184 : BD01.scan tile 64 5184 = true :=
  (@BD01.combine tile 32 32 5184 (@BD01.combine tile 16 16 5184 (@BD01.combine tile 8 8 5184 slice05184 slice05192) (@BD01.combine tile 8 8 5200 slice05200 slice05208)) (@BD01.combine tile 16 16 5216 (@BD01.combine tile 8 8 5216 slice05216 slice05224) (@BD01.combine tile 8 8 5232 slice05232 slice05240)))

end BinaryDeletion.BD05
