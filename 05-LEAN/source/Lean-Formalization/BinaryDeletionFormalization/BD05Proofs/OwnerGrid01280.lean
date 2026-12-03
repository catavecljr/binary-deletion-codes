module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice01280 : BD01.scan tile 8 1280 = true := by decide +kernel
private theorem slice01288 : BD01.scan tile 8 1288 = true := by decide +kernel
private theorem slice01296 : BD01.scan tile 8 1296 = true := by decide +kernel
private theorem slice01304 : BD01.scan tile 8 1304 = true := by decide +kernel
private theorem slice01312 : BD01.scan tile 8 1312 = true := by decide +kernel
private theorem slice01320 : BD01.scan tile 8 1320 = true := by decide +kernel
private theorem slice01328 : BD01.scan tile 8 1328 = true := by decide +kernel
private theorem slice01336 : BD01.scan tile 8 1336 = true := by decide +kernel

theorem checkOwnerGrid01280 : BD01.scan tile 64 1280 = true :=
  (@BD01.combine tile 32 32 1280 (@BD01.combine tile 16 16 1280 (@BD01.combine tile 8 8 1280 slice01280 slice01288) (@BD01.combine tile 8 8 1296 slice01296 slice01304)) (@BD01.combine tile 16 16 1312 (@BD01.combine tile 8 8 1312 slice01312 slice01320) (@BD01.combine tile 8 8 1328 slice01328 slice01336)))

end BinaryDeletion.BD05
