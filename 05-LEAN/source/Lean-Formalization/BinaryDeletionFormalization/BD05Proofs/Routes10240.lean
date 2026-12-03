module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece10240 : BD01.scan routes 32 10240 = true := by decide +kernel
private theorem piece10272 : BD01.scan routes 32 10272 = true := by decide +kernel
private theorem piece10304 : BD01.scan routes 32 10304 = true := by decide +kernel
private theorem piece10336 : BD01.scan routes 32 10336 = true := by decide +kernel
private theorem piece10368 : BD01.scan routes 32 10368 = true := by decide +kernel
private theorem piece10400 : BD01.scan routes 32 10400 = true := by decide +kernel
private theorem piece10432 : BD01.scan routes 32 10432 = true := by decide +kernel
private theorem piece10464 : BD01.scan routes 32 10464 = true := by decide +kernel

theorem checkRoutes10240 : BD01.scan routes 256 10240 = true :=
  (@BD01.combine routes 128 128 10240 (@BD01.combine routes 64 64 10240 (@BD01.combine routes 32 32 10240 piece10240 piece10272) (@BD01.combine routes 32 32 10304 piece10304 piece10336)) (@BD01.combine routes 64 64 10368 (@BD01.combine routes 32 32 10368 piece10368 piece10400) (@BD01.combine routes 32 32 10432 piece10432 piece10464)))

end BinaryDeletion.BD05
