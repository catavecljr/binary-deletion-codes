module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece12800 : BD01.scan routes 32 12800 = true := by decide +kernel
private theorem piece12832 : BD01.scan routes 32 12832 = true := by decide +kernel
private theorem piece12864 : BD01.scan routes 32 12864 = true := by decide +kernel
private theorem piece12896 : BD01.scan routes 32 12896 = true := by decide +kernel
private theorem piece12928 : BD01.scan routes 32 12928 = true := by decide +kernel
private theorem piece12960 : BD01.scan routes 32 12960 = true := by decide +kernel
private theorem piece12992 : BD01.scan routes 32 12992 = true := by decide +kernel
private theorem piece13024 : BD01.scan routes 32 13024 = true := by decide +kernel

theorem checkRoutes12800 : BD01.scan routes 256 12800 = true :=
  (@BD01.combine routes 128 128 12800 (@BD01.combine routes 64 64 12800 (@BD01.combine routes 32 32 12800 piece12800 piece12832) (@BD01.combine routes 32 32 12864 piece12864 piece12896)) (@BD01.combine routes 64 64 12928 (@BD01.combine routes 32 32 12928 piece12928 piece12960) (@BD01.combine routes 32 32 12992 piece12992 piece13024)))

end BinaryDeletion.BD05
