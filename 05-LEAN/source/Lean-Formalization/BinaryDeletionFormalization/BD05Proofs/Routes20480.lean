module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece20480 : BD01.scan routes 32 20480 = true := by decide +kernel
private theorem piece20512 : BD01.scan routes 32 20512 = true := by decide +kernel
private theorem piece20544 : BD01.scan routes 32 20544 = true := by decide +kernel
private theorem piece20576 : BD01.scan routes 32 20576 = true := by decide +kernel
private theorem piece20608 : BD01.scan routes 32 20608 = true := by decide +kernel
private theorem piece20640 : BD01.scan routes 32 20640 = true := by decide +kernel
private theorem piece20672 : BD01.scan routes 32 20672 = true := by decide +kernel
private theorem piece20704 : BD01.scan routes 32 20704 = true := by decide +kernel

theorem checkRoutes20480 : BD01.scan routes 256 20480 = true :=
  (@BD01.combine routes 128 128 20480 (@BD01.combine routes 64 64 20480 (@BD01.combine routes 32 32 20480 piece20480 piece20512) (@BD01.combine routes 32 32 20544 piece20544 piece20576)) (@BD01.combine routes 64 64 20608 (@BD01.combine routes 32 32 20608 piece20608 piece20640) (@BD01.combine routes 32 32 20672 piece20672 piece20704)))

end BinaryDeletion.BD05
