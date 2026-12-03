module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice03392 : BD01.scan tile 8 3392 = true := by decide +kernel
private theorem slice03400 : BD01.scan tile 8 3400 = true := by decide +kernel
private theorem slice03408 : BD01.scan tile 8 3408 = true := by decide +kernel
private theorem slice03416 : BD01.scan tile 8 3416 = true := by decide +kernel
private theorem slice03424 : BD01.scan tile 8 3424 = true := by decide +kernel
private theorem slice03432 : BD01.scan tile 8 3432 = true := by decide +kernel
private theorem slice03440 : BD01.scan tile 8 3440 = true := by decide +kernel
private theorem slice03448 : BD01.scan tile 8 3448 = true := by decide +kernel

theorem checkOwnerGrid03392 : BD01.scan tile 64 3392 = true :=
  (@BD01.combine tile 32 32 3392 (@BD01.combine tile 16 16 3392 (@BD01.combine tile 8 8 3392 slice03392 slice03400) (@BD01.combine tile 8 8 3408 slice03408 slice03416)) (@BD01.combine tile 16 16 3424 (@BD01.combine tile 8 8 3424 slice03424 slice03432) (@BD01.combine tile 8 8 3440 slice03440 slice03448)))

end BinaryDeletion.BD05
