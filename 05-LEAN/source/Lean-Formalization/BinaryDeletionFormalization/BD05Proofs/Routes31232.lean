module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece31232 : BD01.scan routes 32 31232 = true := by decide +kernel
private theorem piece31264 : BD01.scan routes 32 31264 = true := by decide +kernel
private theorem piece31296 : BD01.scan routes 32 31296 = true := by decide +kernel
private theorem piece31328 : BD01.scan routes 32 31328 = true := by decide +kernel
private theorem piece31360 : BD01.scan routes 32 31360 = true := by decide +kernel
private theorem piece31392 : BD01.scan routes 32 31392 = true := by decide +kernel
private theorem piece31424 : BD01.scan routes 32 31424 = true := by decide +kernel
private theorem piece31456 : BD01.scan routes 32 31456 = true := by decide +kernel

theorem checkRoutes31232 : BD01.scan routes 256 31232 = true :=
  (@BD01.combine routes 128 128 31232 (@BD01.combine routes 64 64 31232 (@BD01.combine routes 32 32 31232 piece31232 piece31264) (@BD01.combine routes 32 32 31296 piece31296 piece31328)) (@BD01.combine routes 64 64 31360 (@BD01.combine routes 32 32 31360 piece31360 piece31392) (@BD01.combine routes 32 32 31424 piece31424 piece31456)))

end BinaryDeletion.BD05
