module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice03712 : BD01.scan tile 8 3712 = true := by decide +kernel
private theorem slice03720 : BD01.scan tile 8 3720 = true := by decide +kernel
private theorem slice03728 : BD01.scan tile 8 3728 = true := by decide +kernel
private theorem slice03736 : BD01.scan tile 8 3736 = true := by decide +kernel
private theorem slice03744 : BD01.scan tile 8 3744 = true := by decide +kernel
private theorem slice03752 : BD01.scan tile 8 3752 = true := by decide +kernel
private theorem slice03760 : BD01.scan tile 8 3760 = true := by decide +kernel
private theorem slice03768 : BD01.scan tile 8 3768 = true := by decide +kernel

theorem checkOwnerGrid03712 : BD01.scan tile 64 3712 = true :=
  (@BD01.combine tile 32 32 3712 (@BD01.combine tile 16 16 3712 (@BD01.combine tile 8 8 3712 slice03712 slice03720) (@BD01.combine tile 8 8 3728 slice03728 slice03736)) (@BD01.combine tile 16 16 3744 (@BD01.combine tile 8 8 3744 slice03744 slice03752) (@BD01.combine tile 8 8 3760 slice03760 slice03768)))

end BinaryDeletion.BD05
