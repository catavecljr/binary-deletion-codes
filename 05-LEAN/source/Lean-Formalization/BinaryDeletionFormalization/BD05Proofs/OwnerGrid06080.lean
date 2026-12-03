module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice06080 : BD01.scan tile 8 6080 = true := by decide +kernel
private theorem slice06088 : BD01.scan tile 8 6088 = true := by decide +kernel
private theorem slice06096 : BD01.scan tile 8 6096 = true := by decide +kernel
private theorem slice06104 : BD01.scan tile 8 6104 = true := by decide +kernel
private theorem slice06112 : BD01.scan tile 8 6112 = true := by decide +kernel
private theorem slice06120 : BD01.scan tile 8 6120 = true := by decide +kernel
private theorem slice06128 : BD01.scan tile 8 6128 = true := by decide +kernel
private theorem slice06136 : BD01.scan tile 8 6136 = true := by decide +kernel

theorem checkOwnerGrid06080 : BD01.scan tile 64 6080 = true :=
  (@BD01.combine tile 32 32 6080 (@BD01.combine tile 16 16 6080 (@BD01.combine tile 8 8 6080 slice06080 slice06088) (@BD01.combine tile 8 8 6096 slice06096 slice06104)) (@BD01.combine tile 16 16 6112 (@BD01.combine tile 8 8 6112 slice06112 slice06120) (@BD01.combine tile 8 8 6128 slice06128 slice06136)))

end BinaryDeletion.BD05
