module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece21248 : BD01.scan routes 32 21248 = true := by decide +kernel
private theorem piece21280 : BD01.scan routes 32 21280 = true := by decide +kernel
private theorem piece21312 : BD01.scan routes 32 21312 = true := by decide +kernel
private theorem piece21344 : BD01.scan routes 32 21344 = true := by decide +kernel
private theorem piece21376 : BD01.scan routes 32 21376 = true := by decide +kernel
private theorem piece21408 : BD01.scan routes 32 21408 = true := by decide +kernel
private theorem piece21440 : BD01.scan routes 32 21440 = true := by decide +kernel
private theorem piece21472 : BD01.scan routes 32 21472 = true := by decide +kernel

theorem checkRoutes21248 : BD01.scan routes 256 21248 = true :=
  (@BD01.combine routes 128 128 21248 (@BD01.combine routes 64 64 21248 (@BD01.combine routes 32 32 21248 piece21248 piece21280) (@BD01.combine routes 32 32 21312 piece21312 piece21344)) (@BD01.combine routes 64 64 21376 (@BD01.combine routes 32 32 21376 piece21376 piece21408) (@BD01.combine routes 32 32 21440 piece21440 piece21472)))

end BinaryDeletion.BD05
