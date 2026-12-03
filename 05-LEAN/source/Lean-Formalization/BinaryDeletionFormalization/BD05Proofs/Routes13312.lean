module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece13312 : BD01.scan routes 32 13312 = true := by decide +kernel
private theorem piece13344 : BD01.scan routes 32 13344 = true := by decide +kernel
private theorem piece13376 : BD01.scan routes 32 13376 = true := by decide +kernel
private theorem piece13408 : BD01.scan routes 32 13408 = true := by decide +kernel
private theorem piece13440 : BD01.scan routes 32 13440 = true := by decide +kernel
private theorem piece13472 : BD01.scan routes 32 13472 = true := by decide +kernel
private theorem piece13504 : BD01.scan routes 32 13504 = true := by decide +kernel
private theorem piece13536 : BD01.scan routes 32 13536 = true := by decide +kernel

theorem checkRoutes13312 : BD01.scan routes 256 13312 = true :=
  (@BD01.combine routes 128 128 13312 (@BD01.combine routes 64 64 13312 (@BD01.combine routes 32 32 13312 piece13312 piece13344) (@BD01.combine routes 32 32 13376 piece13376 piece13408)) (@BD01.combine routes 64 64 13440 (@BD01.combine routes 32 32 13440 piece13440 piece13472) (@BD01.combine routes 32 32 13504 piece13504 piece13536)))

end BinaryDeletion.BD05
