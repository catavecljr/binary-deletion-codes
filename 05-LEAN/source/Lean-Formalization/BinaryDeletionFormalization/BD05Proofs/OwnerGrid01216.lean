module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice01216 : BD01.scan tile 8 1216 = true := by decide +kernel
private theorem slice01224 : BD01.scan tile 8 1224 = true := by decide +kernel
private theorem slice01232 : BD01.scan tile 8 1232 = true := by decide +kernel
private theorem slice01240 : BD01.scan tile 8 1240 = true := by decide +kernel
private theorem slice01248 : BD01.scan tile 8 1248 = true := by decide +kernel
private theorem slice01256 : BD01.scan tile 8 1256 = true := by decide +kernel
private theorem slice01264 : BD01.scan tile 8 1264 = true := by decide +kernel
private theorem slice01272 : BD01.scan tile 8 1272 = true := by decide +kernel

theorem checkOwnerGrid01216 : BD01.scan tile 64 1216 = true :=
  (@BD01.combine tile 32 32 1216 (@BD01.combine tile 16 16 1216 (@BD01.combine tile 8 8 1216 slice01216 slice01224) (@BD01.combine tile 8 8 1232 slice01232 slice01240)) (@BD01.combine tile 16 16 1248 (@BD01.combine tile 8 8 1248 slice01248 slice01256) (@BD01.combine tile 8 8 1264 slice01264 slice01272)))

end BinaryDeletion.BD05
