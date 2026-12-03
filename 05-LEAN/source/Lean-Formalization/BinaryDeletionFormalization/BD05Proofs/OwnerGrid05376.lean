module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice05376 : BD01.scan tile 8 5376 = true := by decide +kernel
private theorem slice05384 : BD01.scan tile 8 5384 = true := by decide +kernel
private theorem slice05392 : BD01.scan tile 8 5392 = true := by decide +kernel
private theorem slice05400 : BD01.scan tile 8 5400 = true := by decide +kernel
private theorem slice05408 : BD01.scan tile 8 5408 = true := by decide +kernel
private theorem slice05416 : BD01.scan tile 8 5416 = true := by decide +kernel
private theorem slice05424 : BD01.scan tile 8 5424 = true := by decide +kernel
private theorem slice05432 : BD01.scan tile 8 5432 = true := by decide +kernel

theorem checkOwnerGrid05376 : BD01.scan tile 64 5376 = true :=
  (@BD01.combine tile 32 32 5376 (@BD01.combine tile 16 16 5376 (@BD01.combine tile 8 8 5376 slice05376 slice05384) (@BD01.combine tile 8 8 5392 slice05392 slice05400)) (@BD01.combine tile 16 16 5408 (@BD01.combine tile 8 8 5408 slice05408 slice05416) (@BD01.combine tile 8 8 5424 slice05424 slice05432)))

end BinaryDeletion.BD05
