module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice05248 : BD01.scan tile 8 5248 = true := by decide +kernel
private theorem slice05256 : BD01.scan tile 8 5256 = true := by decide +kernel
private theorem slice05264 : BD01.scan tile 8 5264 = true := by decide +kernel
private theorem slice05272 : BD01.scan tile 8 5272 = true := by decide +kernel
private theorem slice05280 : BD01.scan tile 8 5280 = true := by decide +kernel
private theorem slice05288 : BD01.scan tile 8 5288 = true := by decide +kernel
private theorem slice05296 : BD01.scan tile 8 5296 = true := by decide +kernel
private theorem slice05304 : BD01.scan tile 8 5304 = true := by decide +kernel

theorem checkOwnerGrid05248 : BD01.scan tile 64 5248 = true :=
  (@BD01.combine tile 32 32 5248 (@BD01.combine tile 16 16 5248 (@BD01.combine tile 8 8 5248 slice05248 slice05256) (@BD01.combine tile 8 8 5264 slice05264 slice05272)) (@BD01.combine tile 16 16 5280 (@BD01.combine tile 8 8 5280 slice05280 slice05288) (@BD01.combine tile 8 8 5296 slice05296 slice05304)))

end BinaryDeletion.BD05
