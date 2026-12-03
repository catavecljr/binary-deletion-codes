module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice04224 : BD01.scan tile 8 4224 = true := by decide +kernel
private theorem slice04232 : BD01.scan tile 8 4232 = true := by decide +kernel
private theorem slice04240 : BD01.scan tile 8 4240 = true := by decide +kernel
private theorem slice04248 : BD01.scan tile 8 4248 = true := by decide +kernel
private theorem slice04256 : BD01.scan tile 8 4256 = true := by decide +kernel
private theorem slice04264 : BD01.scan tile 8 4264 = true := by decide +kernel
private theorem slice04272 : BD01.scan tile 8 4272 = true := by decide +kernel
private theorem slice04280 : BD01.scan tile 8 4280 = true := by decide +kernel

theorem checkOwnerGrid04224 : BD01.scan tile 64 4224 = true :=
  (@BD01.combine tile 32 32 4224 (@BD01.combine tile 16 16 4224 (@BD01.combine tile 8 8 4224 slice04224 slice04232) (@BD01.combine tile 8 8 4240 slice04240 slice04248)) (@BD01.combine tile 16 16 4256 (@BD01.combine tile 8 8 4256 slice04256 slice04264) (@BD01.combine tile 8 8 4272 slice04272 slice04280)))

end BinaryDeletion.BD05
