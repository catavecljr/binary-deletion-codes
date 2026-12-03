module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice01472 : BD01.scan tile 8 1472 = true := by decide +kernel
private theorem slice01480 : BD01.scan tile 8 1480 = true := by decide +kernel
private theorem slice01488 : BD01.scan tile 8 1488 = true := by decide +kernel
private theorem slice01496 : BD01.scan tile 8 1496 = true := by decide +kernel
private theorem slice01504 : BD01.scan tile 8 1504 = true := by decide +kernel
private theorem slice01512 : BD01.scan tile 8 1512 = true := by decide +kernel
private theorem slice01520 : BD01.scan tile 8 1520 = true := by decide +kernel
private theorem slice01528 : BD01.scan tile 8 1528 = true := by decide +kernel

theorem checkOwnerGrid01472 : BD01.scan tile 64 1472 = true :=
  (@BD01.combine tile 32 32 1472 (@BD01.combine tile 16 16 1472 (@BD01.combine tile 8 8 1472 slice01472 slice01480) (@BD01.combine tile 8 8 1488 slice01488 slice01496)) (@BD01.combine tile 16 16 1504 (@BD01.combine tile 8 8 1504 slice01504 slice01512) (@BD01.combine tile 8 8 1520 slice01520 slice01528)))

end BinaryDeletion.BD05
