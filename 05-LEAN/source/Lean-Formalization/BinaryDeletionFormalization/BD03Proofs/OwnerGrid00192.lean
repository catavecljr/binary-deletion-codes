module

public import BinaryDeletionFormalization.BD03Grid

public section
namespace BinaryDeletion.BD03

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice00192 : BD01.scan tile 8 192 = true := by decide +kernel
private theorem slice00200 : BD01.scan tile 8 200 = true := by decide +kernel
private theorem slice00208 : BD01.scan tile 8 208 = true := by decide +kernel
private theorem slice00216 : BD01.scan tile 8 216 = true := by decide +kernel
private theorem slice00224 : BD01.scan tile 8 224 = true := by decide +kernel
private theorem slice00232 : BD01.scan tile 8 232 = true := by decide +kernel
private theorem slice00240 : BD01.scan tile 8 240 = true := by decide +kernel
private theorem slice00248 : BD01.scan tile 8 248 = true := by decide +kernel

theorem checkOwnerGrid00192 : BD01.scan tile 64 192 = true :=
  (@BD01.combine tile 32 32 192 (@BD01.combine tile 16 16 192 (@BD01.combine tile 8 8 192 slice00192 slice00200) (@BD01.combine tile 8 8 208 slice00208 slice00216)) (@BD01.combine tile 16 16 224 (@BD01.combine tile 8 8 224 slice00224 slice00232) (@BD01.combine tile 8 8 240 slice00240 slice00248)))

end BinaryDeletion.BD03
