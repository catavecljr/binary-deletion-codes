module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece16128 : BD01.scan routes 32 16128 = true := by decide +kernel
private theorem piece16160 : BD01.scan routes 32 16160 = true := by decide +kernel
private theorem piece16192 : BD01.scan routes 32 16192 = true := by decide +kernel
private theorem piece16224 : BD01.scan routes 32 16224 = true := by decide +kernel
private theorem piece16256 : BD01.scan routes 32 16256 = true := by decide +kernel
private theorem piece16288 : BD01.scan routes 32 16288 = true := by decide +kernel
private theorem piece16320 : BD01.scan routes 32 16320 = true := by decide +kernel
private theorem piece16352 : BD01.scan routes 32 16352 = true := by decide +kernel

theorem checkRoutes16128 : BD01.scan routes 256 16128 = true :=
  (@BD01.combine routes 128 128 16128 (@BD01.combine routes 64 64 16128 (@BD01.combine routes 32 32 16128 piece16128 piece16160) (@BD01.combine routes 32 32 16192 piece16192 piece16224)) (@BD01.combine routes 64 64 16256 (@BD01.combine routes 32 32 16256 piece16256 piece16288) (@BD01.combine routes 32 32 16320 piece16320 piece16352)))

end BinaryDeletion.BD05
