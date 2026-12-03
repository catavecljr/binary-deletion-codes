module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece31488 : BD01.scan routes 32 31488 = true := by decide +kernel
private theorem piece31520 : BD01.scan routes 32 31520 = true := by decide +kernel
private theorem piece31552 : BD01.scan routes 32 31552 = true := by decide +kernel
private theorem piece31584 : BD01.scan routes 32 31584 = true := by decide +kernel
private theorem piece31616 : BD01.scan routes 32 31616 = true := by decide +kernel
private theorem piece31648 : BD01.scan routes 32 31648 = true := by decide +kernel
private theorem piece31680 : BD01.scan routes 32 31680 = true := by decide +kernel
private theorem piece31712 : BD01.scan routes 32 31712 = true := by decide +kernel

theorem checkRoutes31488 : BD01.scan routes 256 31488 = true :=
  (@BD01.combine routes 128 128 31488 (@BD01.combine routes 64 64 31488 (@BD01.combine routes 32 32 31488 piece31488 piece31520) (@BD01.combine routes 32 32 31552 piece31552 piece31584)) (@BD01.combine routes 64 64 31616 (@BD01.combine routes 32 32 31616 piece31616 piece31648) (@BD01.combine routes 32 32 31680 piece31680 piece31712)))

end BinaryDeletion.BD05
