module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece13568 : BD01.scan routes 32 13568 = true := by decide +kernel
private theorem piece13600 : BD01.scan routes 32 13600 = true := by decide +kernel
private theorem piece13632 : BD01.scan routes 32 13632 = true := by decide +kernel
private theorem piece13664 : BD01.scan routes 32 13664 = true := by decide +kernel
private theorem piece13696 : BD01.scan routes 32 13696 = true := by decide +kernel
private theorem piece13728 : BD01.scan routes 32 13728 = true := by decide +kernel
private theorem piece13760 : BD01.scan routes 32 13760 = true := by decide +kernel
private theorem piece13792 : BD01.scan routes 32 13792 = true := by decide +kernel

theorem checkRoutes13568 : BD01.scan routes 256 13568 = true :=
  (@BD01.combine routes 128 128 13568 (@BD01.combine routes 64 64 13568 (@BD01.combine routes 32 32 13568 piece13568 piece13600) (@BD01.combine routes 32 32 13632 piece13632 piece13664)) (@BD01.combine routes 64 64 13696 (@BD01.combine routes 32 32 13696 piece13696 piece13728) (@BD01.combine routes 32 32 13760 piece13760 piece13792)))

end BinaryDeletion.BD05
