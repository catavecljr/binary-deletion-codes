module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece25088 : BD01.scan routes 32 25088 = true := by decide +kernel
private theorem piece25120 : BD01.scan routes 32 25120 = true := by decide +kernel
private theorem piece25152 : BD01.scan routes 32 25152 = true := by decide +kernel
private theorem piece25184 : BD01.scan routes 32 25184 = true := by decide +kernel
private theorem piece25216 : BD01.scan routes 32 25216 = true := by decide +kernel
private theorem piece25248 : BD01.scan routes 32 25248 = true := by decide +kernel
private theorem piece25280 : BD01.scan routes 32 25280 = true := by decide +kernel
private theorem piece25312 : BD01.scan routes 32 25312 = true := by decide +kernel

theorem checkRoutes25088 : BD01.scan routes 256 25088 = true :=
  (@BD01.combine routes 128 128 25088 (@BD01.combine routes 64 64 25088 (@BD01.combine routes 32 32 25088 piece25088 piece25120) (@BD01.combine routes 32 32 25152 piece25152 piece25184)) (@BD01.combine routes 64 64 25216 (@BD01.combine routes 32 32 25216 piece25216 piece25248) (@BD01.combine routes 32 32 25280 piece25280 piece25312)))

end BinaryDeletion.BD05
