module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice05120 : BD01.scan tile 8 5120 = true := by decide +kernel
private theorem slice05128 : BD01.scan tile 8 5128 = true := by decide +kernel
private theorem slice05136 : BD01.scan tile 8 5136 = true := by decide +kernel
private theorem slice05144 : BD01.scan tile 8 5144 = true := by decide +kernel
private theorem slice05152 : BD01.scan tile 8 5152 = true := by decide +kernel
private theorem slice05160 : BD01.scan tile 8 5160 = true := by decide +kernel
private theorem slice05168 : BD01.scan tile 8 5168 = true := by decide +kernel
private theorem slice05176 : BD01.scan tile 8 5176 = true := by decide +kernel

theorem checkOwnerGrid05120 : BD01.scan tile 64 5120 = true :=
  (@BD01.combine tile 32 32 5120 (@BD01.combine tile 16 16 5120 (@BD01.combine tile 8 8 5120 slice05120 slice05128) (@BD01.combine tile 8 8 5136 slice05136 slice05144)) (@BD01.combine tile 16 16 5152 (@BD01.combine tile 8 8 5152 slice05152 slice05160) (@BD01.combine tile 8 8 5168 slice05168 slice05176)))

end BinaryDeletion.BD05
