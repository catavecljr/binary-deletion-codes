module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice01408 : BD01.scan tile 8 1408 = true := by decide +kernel
private theorem slice01416 : BD01.scan tile 8 1416 = true := by decide +kernel
private theorem slice01424 : BD01.scan tile 8 1424 = true := by decide +kernel
private theorem slice01432 : BD01.scan tile 8 1432 = true := by decide +kernel
private theorem slice01440 : BD01.scan tile 8 1440 = true := by decide +kernel
private theorem slice01448 : BD01.scan tile 8 1448 = true := by decide +kernel
private theorem slice01456 : BD01.scan tile 8 1456 = true := by decide +kernel
private theorem slice01464 : BD01.scan tile 8 1464 = true := by decide +kernel

theorem checkOwnerGrid01408 : BD01.scan tile 64 1408 = true :=
  (@BD01.combine tile 32 32 1408 (@BD01.combine tile 16 16 1408 (@BD01.combine tile 8 8 1408 slice01408 slice01416) (@BD01.combine tile 8 8 1424 slice01424 slice01432)) (@BD01.combine tile 16 16 1440 (@BD01.combine tile 8 8 1440 slice01440 slice01448) (@BD01.combine tile 8 8 1456 slice01456 slice01464)))

end BinaryDeletion.BD05
