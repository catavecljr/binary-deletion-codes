module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice01792 : BD01.scan tile 8 1792 = true := by decide +kernel
private theorem slice01800 : BD01.scan tile 8 1800 = true := by decide +kernel
private theorem slice01808 : BD01.scan tile 8 1808 = true := by decide +kernel
private theorem slice01816 : BD01.scan tile 8 1816 = true := by decide +kernel
private theorem slice01824 : BD01.scan tile 8 1824 = true := by decide +kernel
private theorem slice01832 : BD01.scan tile 8 1832 = true := by decide +kernel
private theorem slice01840 : BD01.scan tile 8 1840 = true := by decide +kernel
private theorem slice01848 : BD01.scan tile 8 1848 = true := by decide +kernel

theorem checkOwnerGrid01792 : BD01.scan tile 64 1792 = true :=
  (@BD01.combine tile 32 32 1792 (@BD01.combine tile 16 16 1792 (@BD01.combine tile 8 8 1792 slice01792 slice01800) (@BD01.combine tile 8 8 1808 slice01808 slice01816)) (@BD01.combine tile 16 16 1824 (@BD01.combine tile 8 8 1824 slice01824 slice01832) (@BD01.combine tile 8 8 1840 slice01840 slice01848)))

end BinaryDeletion.BD05
