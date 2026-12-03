module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice01344 : BD01.scan tile 8 1344 = true := by decide +kernel
private theorem slice01352 : BD01.scan tile 8 1352 = true := by decide +kernel
private theorem slice01360 : BD01.scan tile 8 1360 = true := by decide +kernel
private theorem slice01368 : BD01.scan tile 8 1368 = true := by decide +kernel
private theorem slice01376 : BD01.scan tile 8 1376 = true := by decide +kernel
private theorem slice01384 : BD01.scan tile 8 1384 = true := by decide +kernel
private theorem slice01392 : BD01.scan tile 8 1392 = true := by decide +kernel
private theorem slice01400 : BD01.scan tile 8 1400 = true := by decide +kernel

theorem checkOwnerGrid01344 : BD01.scan tile 64 1344 = true :=
  (@BD01.combine tile 32 32 1344 (@BD01.combine tile 16 16 1344 (@BD01.combine tile 8 8 1344 slice01344 slice01352) (@BD01.combine tile 8 8 1360 slice01360 slice01368)) (@BD01.combine tile 16 16 1376 (@BD01.combine tile 8 8 1376 slice01376 slice01384) (@BD01.combine tile 8 8 1392 slice01392 slice01400)))

end BinaryDeletion.BD05
