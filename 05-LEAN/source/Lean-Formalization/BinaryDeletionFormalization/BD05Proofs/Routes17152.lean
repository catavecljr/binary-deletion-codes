module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece17152 : BD01.scan routes 32 17152 = true := by decide +kernel
private theorem piece17184 : BD01.scan routes 32 17184 = true := by decide +kernel
private theorem piece17216 : BD01.scan routes 32 17216 = true := by decide +kernel
private theorem piece17248 : BD01.scan routes 32 17248 = true := by decide +kernel
private theorem piece17280 : BD01.scan routes 32 17280 = true := by decide +kernel
private theorem piece17312 : BD01.scan routes 32 17312 = true := by decide +kernel
private theorem piece17344 : BD01.scan routes 32 17344 = true := by decide +kernel
private theorem piece17376 : BD01.scan routes 32 17376 = true := by decide +kernel

theorem checkRoutes17152 : BD01.scan routes 256 17152 = true :=
  (@BD01.combine routes 128 128 17152 (@BD01.combine routes 64 64 17152 (@BD01.combine routes 32 32 17152 piece17152 piece17184) (@BD01.combine routes 32 32 17216 piece17216 piece17248)) (@BD01.combine routes 64 64 17280 (@BD01.combine routes 32 32 17280 piece17280 piece17312) (@BD01.combine routes 32 32 17344 piece17344 piece17376)))

end BinaryDeletion.BD05
