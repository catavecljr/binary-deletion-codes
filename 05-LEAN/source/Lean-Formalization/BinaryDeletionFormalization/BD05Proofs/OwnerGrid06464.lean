module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice06464 : BD01.scan tile 8 6464 = true := by decide +kernel
private theorem slice06472 : BD01.scan tile 8 6472 = true := by decide +kernel
private theorem slice06480 : BD01.scan tile 8 6480 = true := by decide +kernel
private theorem slice06488 : BD01.scan tile 8 6488 = true := by decide +kernel
private theorem slice06496 : BD01.scan tile 8 6496 = true := by decide +kernel
private theorem slice06504 : BD01.scan tile 8 6504 = true := by decide +kernel
private theorem slice06512 : BD01.scan tile 8 6512 = true := by decide +kernel
private theorem slice06520 : BD01.scan tile 8 6520 = true := by decide +kernel

theorem checkOwnerGrid06464 : BD01.scan tile 64 6464 = true :=
  (@BD01.combine tile 32 32 6464 (@BD01.combine tile 16 16 6464 (@BD01.combine tile 8 8 6464 slice06464 slice06472) (@BD01.combine tile 8 8 6480 slice06480 slice06488)) (@BD01.combine tile 16 16 6496 (@BD01.combine tile 8 8 6496 slice06496 slice06504) (@BD01.combine tile 8 8 6512 slice06512 slice06520)))

end BinaryDeletion.BD05
