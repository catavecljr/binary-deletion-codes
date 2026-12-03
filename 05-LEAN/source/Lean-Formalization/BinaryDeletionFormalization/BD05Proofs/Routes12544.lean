module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece12544 : BD01.scan routes 32 12544 = true := by decide +kernel
private theorem piece12576 : BD01.scan routes 32 12576 = true := by decide +kernel
private theorem piece12608 : BD01.scan routes 32 12608 = true := by decide +kernel
private theorem piece12640 : BD01.scan routes 32 12640 = true := by decide +kernel
private theorem piece12672 : BD01.scan routes 32 12672 = true := by decide +kernel
private theorem piece12704 : BD01.scan routes 32 12704 = true := by decide +kernel
private theorem piece12736 : BD01.scan routes 32 12736 = true := by decide +kernel
private theorem piece12768 : BD01.scan routes 32 12768 = true := by decide +kernel

theorem checkRoutes12544 : BD01.scan routes 256 12544 = true :=
  (@BD01.combine routes 128 128 12544 (@BD01.combine routes 64 64 12544 (@BD01.combine routes 32 32 12544 piece12544 piece12576) (@BD01.combine routes 32 32 12608 piece12608 piece12640)) (@BD01.combine routes 64 64 12672 (@BD01.combine routes 32 32 12672 piece12672 piece12704) (@BD01.combine routes 32 32 12736 piece12736 piece12768)))

end BinaryDeletion.BD05
