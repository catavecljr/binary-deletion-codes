module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice00128 : BD01.scan tile 8 128 = true := by decide +kernel
private theorem slice00136 : BD01.scan tile 8 136 = true := by decide +kernel
private theorem slice00144 : BD01.scan tile 8 144 = true := by decide +kernel
private theorem slice00152 : BD01.scan tile 8 152 = true := by decide +kernel
private theorem slice00160 : BD01.scan tile 8 160 = true := by decide +kernel
private theorem slice00168 : BD01.scan tile 8 168 = true := by decide +kernel
private theorem slice00176 : BD01.scan tile 8 176 = true := by decide +kernel
private theorem slice00184 : BD01.scan tile 8 184 = true := by decide +kernel

theorem checkOwnerGrid00128 : BD01.scan tile 64 128 = true :=
  (@BD01.combine tile 32 32 128 (@BD01.combine tile 16 16 128 (@BD01.combine tile 8 8 128 slice00128 slice00136) (@BD01.combine tile 8 8 144 slice00144 slice00152)) (@BD01.combine tile 16 16 160 (@BD01.combine tile 8 8 160 slice00160 slice00168) (@BD01.combine tile 8 8 176 slice00176 slice00184)))

end BinaryDeletion.BD05
