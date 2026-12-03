module

public import BinaryDeletionFormalization.BD03Grid

public section
namespace BinaryDeletion.BD03

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice00384 : BD01.scan tile 8 384 = true := by decide +kernel
private theorem slice00392 : BD01.scan tile 8 392 = true := by decide +kernel
private theorem slice00400 : BD01.scan tile 8 400 = true := by decide +kernel
private theorem slice00408 : BD01.scan tile 8 408 = true := by decide +kernel
private theorem slice00416 : BD01.scan tile 8 416 = true := by decide +kernel
private theorem slice00424 : BD01.scan tile 8 424 = true := by decide +kernel
private theorem slice00432 : BD01.scan tile 8 432 = true := by decide +kernel
private theorem slice00440 : BD01.scan tile 8 440 = true := by decide +kernel

theorem checkOwnerGrid00384 : BD01.scan tile 64 384 = true :=
  (@BD01.combine tile 32 32 384 (@BD01.combine tile 16 16 384 (@BD01.combine tile 8 8 384 slice00384 slice00392) (@BD01.combine tile 8 8 400 slice00400 slice00408)) (@BD01.combine tile 16 16 416 (@BD01.combine tile 8 8 416 slice00416 slice00424) (@BD01.combine tile 8 8 432 slice00432 slice00440)))

end BinaryDeletion.BD03
