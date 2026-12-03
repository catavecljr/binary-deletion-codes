module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice04352 : BD01.scan tile 8 4352 = true := by decide +kernel
private theorem slice04360 : BD01.scan tile 8 4360 = true := by decide +kernel
private theorem slice04368 : BD01.scan tile 8 4368 = true := by decide +kernel
private theorem slice04376 : BD01.scan tile 8 4376 = true := by decide +kernel
private theorem slice04384 : BD01.scan tile 8 4384 = true := by decide +kernel
private theorem slice04392 : BD01.scan tile 8 4392 = true := by decide +kernel
private theorem slice04400 : BD01.scan tile 8 4400 = true := by decide +kernel
private theorem slice04408 : BD01.scan tile 8 4408 = true := by decide +kernel

theorem checkOwnerGrid04352 : BD01.scan tile 64 4352 = true :=
  (@BD01.combine tile 32 32 4352 (@BD01.combine tile 16 16 4352 (@BD01.combine tile 8 8 4352 slice04352 slice04360) (@BD01.combine tile 8 8 4368 slice04368 slice04376)) (@BD01.combine tile 16 16 4384 (@BD01.combine tile 8 8 4384 slice04384 slice04392) (@BD01.combine tile 8 8 4400 slice04400 slice04408)))

end BinaryDeletion.BD05
