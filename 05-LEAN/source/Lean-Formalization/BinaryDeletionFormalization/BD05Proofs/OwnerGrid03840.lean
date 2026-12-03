module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice03840 : BD01.scan tile 8 3840 = true := by decide +kernel
private theorem slice03848 : BD01.scan tile 8 3848 = true := by decide +kernel
private theorem slice03856 : BD01.scan tile 8 3856 = true := by decide +kernel
private theorem slice03864 : BD01.scan tile 8 3864 = true := by decide +kernel
private theorem slice03872 : BD01.scan tile 8 3872 = true := by decide +kernel
private theorem slice03880 : BD01.scan tile 8 3880 = true := by decide +kernel
private theorem slice03888 : BD01.scan tile 8 3888 = true := by decide +kernel
private theorem slice03896 : BD01.scan tile 8 3896 = true := by decide +kernel

theorem checkOwnerGrid03840 : BD01.scan tile 64 3840 = true :=
  (@BD01.combine tile 32 32 3840 (@BD01.combine tile 16 16 3840 (@BD01.combine tile 8 8 3840 slice03840 slice03848) (@BD01.combine tile 8 8 3856 slice03856 slice03864)) (@BD01.combine tile 16 16 3872 (@BD01.combine tile 8 8 3872 slice03872 slice03880) (@BD01.combine tile 8 8 3888 slice03888 slice03896)))

end BinaryDeletion.BD05
