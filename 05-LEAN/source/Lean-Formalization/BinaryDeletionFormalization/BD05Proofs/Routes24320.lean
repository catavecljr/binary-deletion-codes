module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece24320 : BD01.scan routes 32 24320 = true := by decide +kernel
private theorem piece24352 : BD01.scan routes 32 24352 = true := by decide +kernel
private theorem piece24384 : BD01.scan routes 32 24384 = true := by decide +kernel
private theorem piece24416 : BD01.scan routes 32 24416 = true := by decide +kernel
private theorem piece24448 : BD01.scan routes 32 24448 = true := by decide +kernel
private theorem piece24480 : BD01.scan routes 32 24480 = true := by decide +kernel
private theorem piece24512 : BD01.scan routes 32 24512 = true := by decide +kernel
private theorem piece24544 : BD01.scan routes 32 24544 = true := by decide +kernel

theorem checkRoutes24320 : BD01.scan routes 256 24320 = true :=
  (@BD01.combine routes 128 128 24320 (@BD01.combine routes 64 64 24320 (@BD01.combine routes 32 32 24320 piece24320 piece24352) (@BD01.combine routes 32 32 24384 piece24384 piece24416)) (@BD01.combine routes 64 64 24448 (@BD01.combine routes 32 32 24448 piece24448 piece24480) (@BD01.combine routes 32 32 24512 piece24512 piece24544)))

end BinaryDeletion.BD05
