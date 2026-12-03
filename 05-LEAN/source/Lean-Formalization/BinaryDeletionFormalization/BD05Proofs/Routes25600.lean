module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece25600 : BD01.scan routes 32 25600 = true := by decide +kernel
private theorem piece25632 : BD01.scan routes 32 25632 = true := by decide +kernel
private theorem piece25664 : BD01.scan routes 32 25664 = true := by decide +kernel
private theorem piece25696 : BD01.scan routes 32 25696 = true := by decide +kernel
private theorem piece25728 : BD01.scan routes 32 25728 = true := by decide +kernel
private theorem piece25760 : BD01.scan routes 32 25760 = true := by decide +kernel
private theorem piece25792 : BD01.scan routes 32 25792 = true := by decide +kernel
private theorem piece25824 : BD01.scan routes 32 25824 = true := by decide +kernel

theorem checkRoutes25600 : BD01.scan routes 256 25600 = true :=
  (@BD01.combine routes 128 128 25600 (@BD01.combine routes 64 64 25600 (@BD01.combine routes 32 32 25600 piece25600 piece25632) (@BD01.combine routes 32 32 25664 piece25664 piece25696)) (@BD01.combine routes 64 64 25728 (@BD01.combine routes 32 32 25728 piece25728 piece25760) (@BD01.combine routes 32 32 25792 piece25792 piece25824)))

end BinaryDeletion.BD05
