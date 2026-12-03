module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece04352 : BD01.scan routes 32 4352 = true := by decide +kernel
private theorem piece04384 : BD01.scan routes 32 4384 = true := by decide +kernel
private theorem piece04416 : BD01.scan routes 32 4416 = true := by decide +kernel
private theorem piece04448 : BD01.scan routes 32 4448 = true := by decide +kernel
private theorem piece04480 : BD01.scan routes 32 4480 = true := by decide +kernel
private theorem piece04512 : BD01.scan routes 32 4512 = true := by decide +kernel
private theorem piece04544 : BD01.scan routes 32 4544 = true := by decide +kernel
private theorem piece04576 : BD01.scan routes 32 4576 = true := by decide +kernel

theorem checkRoutes04352 : BD01.scan routes 256 4352 = true :=
  (@BD01.combine routes 128 128 4352 (@BD01.combine routes 64 64 4352 (@BD01.combine routes 32 32 4352 piece04352 piece04384) (@BD01.combine routes 32 32 4416 piece04416 piece04448)) (@BD01.combine routes 64 64 4480 (@BD01.combine routes 32 32 4480 piece04480 piece04512) (@BD01.combine routes 32 32 4544 piece04544 piece04576)))

end BinaryDeletion.BD05
