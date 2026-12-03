module

public import BinaryDeletionFormalization.BD03Data

public section
namespace BinaryDeletion.BD03

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece03328 : BD01.scan routes 32 3328 = true := by decide +kernel
private theorem piece03360 : BD01.scan routes 32 3360 = true := by decide +kernel
private theorem piece03392 : BD01.scan routes 32 3392 = true := by decide +kernel
private theorem piece03424 : BD01.scan routes 32 3424 = true := by decide +kernel
private theorem piece03456 : BD01.scan routes 32 3456 = true := by decide +kernel
private theorem piece03488 : BD01.scan routes 32 3488 = true := by decide +kernel
private theorem piece03520 : BD01.scan routes 32 3520 = true := by decide +kernel
private theorem piece03552 : BD01.scan routes 32 3552 = true := by decide +kernel

theorem checkRoutes03328 : BD01.scan routes 256 3328 = true :=
  (@BD01.combine routes 128 128 3328 (@BD01.combine routes 64 64 3328 (@BD01.combine routes 32 32 3328 piece03328 piece03360) (@BD01.combine routes 32 32 3392 piece03392 piece03424)) (@BD01.combine routes 64 64 3456 (@BD01.combine routes 32 32 3456 piece03456 piece03488) (@BD01.combine routes 32 32 3520 piece03520 piece03552)))

end BinaryDeletion.BD03
