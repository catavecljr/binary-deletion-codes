module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice05312 : BD01.scan tile 8 5312 = true := by decide +kernel
private theorem slice05320 : BD01.scan tile 8 5320 = true := by decide +kernel
private theorem slice05328 : BD01.scan tile 8 5328 = true := by decide +kernel
private theorem slice05336 : BD01.scan tile 8 5336 = true := by decide +kernel
private theorem slice05344 : BD01.scan tile 8 5344 = true := by decide +kernel
private theorem slice05352 : BD01.scan tile 8 5352 = true := by decide +kernel
private theorem slice05360 : BD01.scan tile 8 5360 = true := by decide +kernel
private theorem slice05368 : BD01.scan tile 8 5368 = true := by decide +kernel

theorem checkOwnerGrid05312 : BD01.scan tile 64 5312 = true :=
  (@BD01.combine tile 32 32 5312 (@BD01.combine tile 16 16 5312 (@BD01.combine tile 8 8 5312 slice05312 slice05320) (@BD01.combine tile 8 8 5328 slice05328 slice05336)) (@BD01.combine tile 16 16 5344 (@BD01.combine tile 8 8 5344 slice05344 slice05352) (@BD01.combine tile 8 8 5360 slice05360 slice05368)))

end BinaryDeletion.BD05
