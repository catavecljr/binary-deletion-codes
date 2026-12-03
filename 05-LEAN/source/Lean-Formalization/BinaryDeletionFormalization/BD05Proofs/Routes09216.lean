module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece09216 : BD01.scan routes 32 9216 = true := by decide +kernel
private theorem piece09248 : BD01.scan routes 32 9248 = true := by decide +kernel
private theorem piece09280 : BD01.scan routes 32 9280 = true := by decide +kernel
private theorem piece09312 : BD01.scan routes 32 9312 = true := by decide +kernel
private theorem piece09344 : BD01.scan routes 32 9344 = true := by decide +kernel
private theorem piece09376 : BD01.scan routes 32 9376 = true := by decide +kernel
private theorem piece09408 : BD01.scan routes 32 9408 = true := by decide +kernel
private theorem piece09440 : BD01.scan routes 32 9440 = true := by decide +kernel

theorem checkRoutes09216 : BD01.scan routes 256 9216 = true :=
  (@BD01.combine routes 128 128 9216 (@BD01.combine routes 64 64 9216 (@BD01.combine routes 32 32 9216 piece09216 piece09248) (@BD01.combine routes 32 32 9280 piece09280 piece09312)) (@BD01.combine routes 64 64 9344 (@BD01.combine routes 32 32 9344 piece09344 piece09376) (@BD01.combine routes 32 32 9408 piece09408 piece09440)))

end BinaryDeletion.BD05
