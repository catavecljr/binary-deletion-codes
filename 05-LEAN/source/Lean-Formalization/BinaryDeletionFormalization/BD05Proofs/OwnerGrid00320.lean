module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice00320 : BD01.scan tile 8 320 = true := by decide +kernel
private theorem slice00328 : BD01.scan tile 8 328 = true := by decide +kernel
private theorem slice00336 : BD01.scan tile 8 336 = true := by decide +kernel
private theorem slice00344 : BD01.scan tile 8 344 = true := by decide +kernel
private theorem slice00352 : BD01.scan tile 8 352 = true := by decide +kernel
private theorem slice00360 : BD01.scan tile 8 360 = true := by decide +kernel
private theorem slice00368 : BD01.scan tile 8 368 = true := by decide +kernel
private theorem slice00376 : BD01.scan tile 8 376 = true := by decide +kernel

theorem checkOwnerGrid00320 : BD01.scan tile 64 320 = true :=
  (@BD01.combine tile 32 32 320 (@BD01.combine tile 16 16 320 (@BD01.combine tile 8 8 320 slice00320 slice00328) (@BD01.combine tile 8 8 336 slice00336 slice00344)) (@BD01.combine tile 16 16 352 (@BD01.combine tile 8 8 352 slice00352 slice00360) (@BD01.combine tile 8 8 368 slice00368 slice00376)))

end BinaryDeletion.BD05
