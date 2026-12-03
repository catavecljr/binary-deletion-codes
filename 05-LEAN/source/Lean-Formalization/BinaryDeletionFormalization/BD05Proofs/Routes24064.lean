module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece24064 : BD01.scan routes 32 24064 = true := by decide +kernel
private theorem piece24096 : BD01.scan routes 32 24096 = true := by decide +kernel
private theorem piece24128 : BD01.scan routes 32 24128 = true := by decide +kernel
private theorem piece24160 : BD01.scan routes 32 24160 = true := by decide +kernel
private theorem piece24192 : BD01.scan routes 32 24192 = true := by decide +kernel
private theorem piece24224 : BD01.scan routes 32 24224 = true := by decide +kernel
private theorem piece24256 : BD01.scan routes 32 24256 = true := by decide +kernel
private theorem piece24288 : BD01.scan routes 32 24288 = true := by decide +kernel

theorem checkRoutes24064 : BD01.scan routes 256 24064 = true :=
  (@BD01.combine routes 128 128 24064 (@BD01.combine routes 64 64 24064 (@BD01.combine routes 32 32 24064 piece24064 piece24096) (@BD01.combine routes 32 32 24128 piece24128 piece24160)) (@BD01.combine routes 64 64 24192 (@BD01.combine routes 32 32 24192 piece24192 piece24224) (@BD01.combine routes 32 32 24256 piece24256 piece24288)))

end BinaryDeletion.BD05
