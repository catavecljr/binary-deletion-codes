module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice07232 : BD01.scan tile 8 7232 = true := by decide +kernel
private theorem slice07240 : BD01.scan tile 8 7240 = true := by decide +kernel
private theorem slice07248 : BD01.scan tile 8 7248 = true := by decide +kernel
private theorem slice07256 : BD01.scan tile 8 7256 = true := by decide +kernel
private theorem slice07264 : BD01.scan tile 8 7264 = true := by decide +kernel
private theorem slice07272 : BD01.scan tile 8 7272 = true := by decide +kernel
private theorem slice07280 : BD01.scan tile 8 7280 = true := by decide +kernel
private theorem slice07288 : BD01.scan tile 8 7288 = true := by decide +kernel

theorem checkOwnerGrid07232 : BD01.scan tile 64 7232 = true :=
  (@BD01.combine tile 32 32 7232 (@BD01.combine tile 16 16 7232 (@BD01.combine tile 8 8 7232 slice07232 slice07240) (@BD01.combine tile 8 8 7248 slice07248 slice07256)) (@BD01.combine tile 16 16 7264 (@BD01.combine tile 8 8 7264 slice07264 slice07272) (@BD01.combine tile 8 8 7280 slice07280 slice07288)))

end BinaryDeletion.BD05
