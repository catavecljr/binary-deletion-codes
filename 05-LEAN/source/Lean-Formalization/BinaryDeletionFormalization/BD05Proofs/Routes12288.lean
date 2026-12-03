module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece12288 : BD01.scan routes 32 12288 = true := by decide +kernel
private theorem piece12320 : BD01.scan routes 32 12320 = true := by decide +kernel
private theorem piece12352 : BD01.scan routes 32 12352 = true := by decide +kernel
private theorem piece12384 : BD01.scan routes 32 12384 = true := by decide +kernel
private theorem piece12416 : BD01.scan routes 32 12416 = true := by decide +kernel
private theorem piece12448 : BD01.scan routes 32 12448 = true := by decide +kernel
private theorem piece12480 : BD01.scan routes 32 12480 = true := by decide +kernel
private theorem piece12512 : BD01.scan routes 32 12512 = true := by decide +kernel

theorem checkRoutes12288 : BD01.scan routes 256 12288 = true :=
  (@BD01.combine routes 128 128 12288 (@BD01.combine routes 64 64 12288 (@BD01.combine routes 32 32 12288 piece12288 piece12320) (@BD01.combine routes 32 32 12352 piece12352 piece12384)) (@BD01.combine routes 64 64 12416 (@BD01.combine routes 32 32 12416 piece12416 piece12448) (@BD01.combine routes 32 32 12480 piece12480 piece12512)))

end BinaryDeletion.BD05
