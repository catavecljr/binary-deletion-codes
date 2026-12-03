module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece01536 : BD01.scan routes 32 1536 = true := by decide +kernel
private theorem piece01568 : BD01.scan routes 32 1568 = true := by decide +kernel
private theorem piece01600 : BD01.scan routes 32 1600 = true := by decide +kernel
private theorem piece01632 : BD01.scan routes 32 1632 = true := by decide +kernel
private theorem piece01664 : BD01.scan routes 32 1664 = true := by decide +kernel
private theorem piece01696 : BD01.scan routes 32 1696 = true := by decide +kernel
private theorem piece01728 : BD01.scan routes 32 1728 = true := by decide +kernel
private theorem piece01760 : BD01.scan routes 32 1760 = true := by decide +kernel

theorem checkRoutes01536 : BD01.scan routes 256 1536 = true :=
  (@BD01.combine routes 128 128 1536 (@BD01.combine routes 64 64 1536 (@BD01.combine routes 32 32 1536 piece01536 piece01568) (@BD01.combine routes 32 32 1600 piece01600 piece01632)) (@BD01.combine routes 64 64 1664 (@BD01.combine routes 32 32 1664 piece01664 piece01696) (@BD01.combine routes 32 32 1728 piece01728 piece01760)))

end BinaryDeletion.BD05
