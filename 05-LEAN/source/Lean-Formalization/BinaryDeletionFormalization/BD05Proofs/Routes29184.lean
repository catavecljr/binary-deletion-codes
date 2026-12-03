module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece29184 : BD01.scan routes 32 29184 = true := by decide +kernel
private theorem piece29216 : BD01.scan routes 32 29216 = true := by decide +kernel
private theorem piece29248 : BD01.scan routes 32 29248 = true := by decide +kernel
private theorem piece29280 : BD01.scan routes 32 29280 = true := by decide +kernel
private theorem piece29312 : BD01.scan routes 32 29312 = true := by decide +kernel
private theorem piece29344 : BD01.scan routes 32 29344 = true := by decide +kernel
private theorem piece29376 : BD01.scan routes 32 29376 = true := by decide +kernel
private theorem piece29408 : BD01.scan routes 32 29408 = true := by decide +kernel

theorem checkRoutes29184 : BD01.scan routes 256 29184 = true :=
  (@BD01.combine routes 128 128 29184 (@BD01.combine routes 64 64 29184 (@BD01.combine routes 32 32 29184 piece29184 piece29216) (@BD01.combine routes 32 32 29248 piece29248 piece29280)) (@BD01.combine routes 64 64 29312 (@BD01.combine routes 32 32 29312 piece29312 piece29344) (@BD01.combine routes 32 32 29376 piece29376 piece29408)))

end BinaryDeletion.BD05
