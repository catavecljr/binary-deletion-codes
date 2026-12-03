module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice03456 : BD01.scan tile 8 3456 = true := by decide +kernel
private theorem slice03464 : BD01.scan tile 8 3464 = true := by decide +kernel
private theorem slice03472 : BD01.scan tile 8 3472 = true := by decide +kernel
private theorem slice03480 : BD01.scan tile 8 3480 = true := by decide +kernel
private theorem slice03488 : BD01.scan tile 8 3488 = true := by decide +kernel
private theorem slice03496 : BD01.scan tile 8 3496 = true := by decide +kernel
private theorem slice03504 : BD01.scan tile 8 3504 = true := by decide +kernel
private theorem slice03512 : BD01.scan tile 8 3512 = true := by decide +kernel

theorem checkOwnerGrid03456 : BD01.scan tile 64 3456 = true :=
  (@BD01.combine tile 32 32 3456 (@BD01.combine tile 16 16 3456 (@BD01.combine tile 8 8 3456 slice03456 slice03464) (@BD01.combine tile 8 8 3472 slice03472 slice03480)) (@BD01.combine tile 16 16 3488 (@BD01.combine tile 8 8 3488 slice03488 slice03496) (@BD01.combine tile 8 8 3504 slice03504 slice03512)))

end BinaryDeletion.BD05
