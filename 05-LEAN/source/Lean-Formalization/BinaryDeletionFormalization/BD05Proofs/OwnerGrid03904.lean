module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice03904 : BD01.scan tile 8 3904 = true := by decide +kernel
private theorem slice03912 : BD01.scan tile 8 3912 = true := by decide +kernel
private theorem slice03920 : BD01.scan tile 8 3920 = true := by decide +kernel
private theorem slice03928 : BD01.scan tile 8 3928 = true := by decide +kernel
private theorem slice03936 : BD01.scan tile 8 3936 = true := by decide +kernel
private theorem slice03944 : BD01.scan tile 8 3944 = true := by decide +kernel
private theorem slice03952 : BD01.scan tile 8 3952 = true := by decide +kernel
private theorem slice03960 : BD01.scan tile 8 3960 = true := by decide +kernel

theorem checkOwnerGrid03904 : BD01.scan tile 64 3904 = true :=
  (@BD01.combine tile 32 32 3904 (@BD01.combine tile 16 16 3904 (@BD01.combine tile 8 8 3904 slice03904 slice03912) (@BD01.combine tile 8 8 3920 slice03920 slice03928)) (@BD01.combine tile 16 16 3936 (@BD01.combine tile 8 8 3936 slice03936 slice03944) (@BD01.combine tile 8 8 3952 slice03952 slice03960)))

end BinaryDeletion.BD05
