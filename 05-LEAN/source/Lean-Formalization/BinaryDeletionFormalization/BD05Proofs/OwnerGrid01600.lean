module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice01600 : BD01.scan tile 8 1600 = true := by decide +kernel
private theorem slice01608 : BD01.scan tile 8 1608 = true := by decide +kernel
private theorem slice01616 : BD01.scan tile 8 1616 = true := by decide +kernel
private theorem slice01624 : BD01.scan tile 8 1624 = true := by decide +kernel
private theorem slice01632 : BD01.scan tile 8 1632 = true := by decide +kernel
private theorem slice01640 : BD01.scan tile 8 1640 = true := by decide +kernel
private theorem slice01648 : BD01.scan tile 8 1648 = true := by decide +kernel
private theorem slice01656 : BD01.scan tile 8 1656 = true := by decide +kernel

theorem checkOwnerGrid01600 : BD01.scan tile 64 1600 = true :=
  (@BD01.combine tile 32 32 1600 (@BD01.combine tile 16 16 1600 (@BD01.combine tile 8 8 1600 slice01600 slice01608) (@BD01.combine tile 8 8 1616 slice01616 slice01624)) (@BD01.combine tile 16 16 1632 (@BD01.combine tile 8 8 1632 slice01632 slice01640) (@BD01.combine tile 8 8 1648 slice01648 slice01656)))

end BinaryDeletion.BD05
