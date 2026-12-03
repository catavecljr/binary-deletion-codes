module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice01664 : BD01.scan tile 8 1664 = true := by decide +kernel
private theorem slice01672 : BD01.scan tile 8 1672 = true := by decide +kernel
private theorem slice01680 : BD01.scan tile 8 1680 = true := by decide +kernel
private theorem slice01688 : BD01.scan tile 8 1688 = true := by decide +kernel
private theorem slice01696 : BD01.scan tile 8 1696 = true := by decide +kernel
private theorem slice01704 : BD01.scan tile 8 1704 = true := by decide +kernel
private theorem slice01712 : BD01.scan tile 8 1712 = true := by decide +kernel
private theorem slice01720 : BD01.scan tile 8 1720 = true := by decide +kernel

theorem checkOwnerGrid01664 : BD01.scan tile 64 1664 = true :=
  (@BD01.combine tile 32 32 1664 (@BD01.combine tile 16 16 1664 (@BD01.combine tile 8 8 1664 slice01664 slice01672) (@BD01.combine tile 8 8 1680 slice01680 slice01688)) (@BD01.combine tile 16 16 1696 (@BD01.combine tile 8 8 1696 slice01696 slice01704) (@BD01.combine tile 8 8 1712 slice01712 slice01720)))

end BinaryDeletion.BD05
