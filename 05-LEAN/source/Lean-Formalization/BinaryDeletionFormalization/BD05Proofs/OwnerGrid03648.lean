module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice03648 : BD01.scan tile 8 3648 = true := by decide +kernel
private theorem slice03656 : BD01.scan tile 8 3656 = true := by decide +kernel
private theorem slice03664 : BD01.scan tile 8 3664 = true := by decide +kernel
private theorem slice03672 : BD01.scan tile 8 3672 = true := by decide +kernel
private theorem slice03680 : BD01.scan tile 8 3680 = true := by decide +kernel
private theorem slice03688 : BD01.scan tile 8 3688 = true := by decide +kernel
private theorem slice03696 : BD01.scan tile 8 3696 = true := by decide +kernel
private theorem slice03704 : BD01.scan tile 8 3704 = true := by decide +kernel

theorem checkOwnerGrid03648 : BD01.scan tile 64 3648 = true :=
  (@BD01.combine tile 32 32 3648 (@BD01.combine tile 16 16 3648 (@BD01.combine tile 8 8 3648 slice03648 slice03656) (@BD01.combine tile 8 8 3664 slice03664 slice03672)) (@BD01.combine tile 16 16 3680 (@BD01.combine tile 8 8 3680 slice03680 slice03688) (@BD01.combine tile 8 8 3696 slice03696 slice03704)))

end BinaryDeletion.BD05
