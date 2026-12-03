module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice01536 : BD01.scan tile 8 1536 = true := by decide +kernel
private theorem slice01544 : BD01.scan tile 8 1544 = true := by decide +kernel
private theorem slice01552 : BD01.scan tile 8 1552 = true := by decide +kernel
private theorem slice01560 : BD01.scan tile 8 1560 = true := by decide +kernel
private theorem slice01568 : BD01.scan tile 8 1568 = true := by decide +kernel
private theorem slice01576 : BD01.scan tile 8 1576 = true := by decide +kernel
private theorem slice01584 : BD01.scan tile 8 1584 = true := by decide +kernel
private theorem slice01592 : BD01.scan tile 8 1592 = true := by decide +kernel

theorem checkOwnerGrid01536 : BD01.scan tile 64 1536 = true :=
  (@BD01.combine tile 32 32 1536 (@BD01.combine tile 16 16 1536 (@BD01.combine tile 8 8 1536 slice01536 slice01544) (@BD01.combine tile 8 8 1552 slice01552 slice01560)) (@BD01.combine tile 16 16 1568 (@BD01.combine tile 8 8 1568 slice01568 slice01576) (@BD01.combine tile 8 8 1584 slice01584 slice01592)))

end BinaryDeletion.BD05
