module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece20224 : BD01.scan routes 32 20224 = true := by decide +kernel
private theorem piece20256 : BD01.scan routes 32 20256 = true := by decide +kernel
private theorem piece20288 : BD01.scan routes 32 20288 = true := by decide +kernel
private theorem piece20320 : BD01.scan routes 32 20320 = true := by decide +kernel
private theorem piece20352 : BD01.scan routes 32 20352 = true := by decide +kernel
private theorem piece20384 : BD01.scan routes 32 20384 = true := by decide +kernel
private theorem piece20416 : BD01.scan routes 32 20416 = true := by decide +kernel
private theorem piece20448 : BD01.scan routes 32 20448 = true := by decide +kernel

theorem checkRoutes20224 : BD01.scan routes 256 20224 = true :=
  (@BD01.combine routes 128 128 20224 (@BD01.combine routes 64 64 20224 (@BD01.combine routes 32 32 20224 piece20224 piece20256) (@BD01.combine routes 32 32 20288 piece20288 piece20320)) (@BD01.combine routes 64 64 20352 (@BD01.combine routes 32 32 20352 piece20352 piece20384) (@BD01.combine routes 32 32 20416 piece20416 piece20448)))

end BinaryDeletion.BD05
