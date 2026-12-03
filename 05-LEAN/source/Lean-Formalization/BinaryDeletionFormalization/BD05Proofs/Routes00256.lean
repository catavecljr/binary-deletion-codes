module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece00256 : BD01.scan routes 32 256 = true := by decide +kernel
private theorem piece00288 : BD01.scan routes 32 288 = true := by decide +kernel
private theorem piece00320 : BD01.scan routes 32 320 = true := by decide +kernel
private theorem piece00352 : BD01.scan routes 32 352 = true := by decide +kernel
private theorem piece00384 : BD01.scan routes 32 384 = true := by decide +kernel
private theorem piece00416 : BD01.scan routes 32 416 = true := by decide +kernel
private theorem piece00448 : BD01.scan routes 32 448 = true := by decide +kernel
private theorem piece00480 : BD01.scan routes 32 480 = true := by decide +kernel

theorem checkRoutes00256 : BD01.scan routes 256 256 = true :=
  (@BD01.combine routes 128 128 256 (@BD01.combine routes 64 64 256 (@BD01.combine routes 32 32 256 piece00256 piece00288) (@BD01.combine routes 32 32 320 piece00320 piece00352)) (@BD01.combine routes 64 64 384 (@BD01.combine routes 32 32 384 piece00384 piece00416) (@BD01.combine routes 32 32 448 piece00448 piece00480)))

end BinaryDeletion.BD05
