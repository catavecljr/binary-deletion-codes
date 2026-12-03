module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice02880 : BD01.scan tile 8 2880 = true := by decide +kernel
private theorem slice02888 : BD01.scan tile 8 2888 = true := by decide +kernel
private theorem slice02896 : BD01.scan tile 8 2896 = true := by decide +kernel
private theorem slice02904 : BD01.scan tile 8 2904 = true := by decide +kernel
private theorem slice02912 : BD01.scan tile 8 2912 = true := by decide +kernel
private theorem slice02920 : BD01.scan tile 8 2920 = true := by decide +kernel
private theorem slice02928 : BD01.scan tile 8 2928 = true := by decide +kernel
private theorem slice02936 : BD01.scan tile 8 2936 = true := by decide +kernel

theorem checkOwnerGrid02880 : BD01.scan tile 64 2880 = true :=
  (@BD01.combine tile 32 32 2880 (@BD01.combine tile 16 16 2880 (@BD01.combine tile 8 8 2880 slice02880 slice02888) (@BD01.combine tile 8 8 2896 slice02896 slice02904)) (@BD01.combine tile 16 16 2912 (@BD01.combine tile 8 8 2912 slice02912 slice02920) (@BD01.combine tile 8 8 2928 slice02928 slice02936)))

end BinaryDeletion.BD05
