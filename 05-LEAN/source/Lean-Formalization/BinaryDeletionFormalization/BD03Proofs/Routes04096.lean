module

public import BinaryDeletionFormalization.BD03Data

public section
namespace BinaryDeletion.BD03

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece04096 : BD01.scan routes 32 4096 = true := by decide +kernel
private theorem piece04128 : BD01.scan routes 32 4128 = true := by decide +kernel
private theorem piece04160 : BD01.scan routes 32 4160 = true := by decide +kernel
private theorem piece04192 : BD01.scan routes 32 4192 = true := by decide +kernel
private theorem piece04224 : BD01.scan routes 32 4224 = true := by decide +kernel
private theorem piece04256 : BD01.scan routes 32 4256 = true := by decide +kernel
private theorem piece04288 : BD01.scan routes 32 4288 = true := by decide +kernel
private theorem piece04320 : BD01.scan routes 32 4320 = true := by decide +kernel

theorem checkRoutes04096 : BD01.scan routes 256 4096 = true :=
  (@BD01.combine routes 128 128 4096 (@BD01.combine routes 64 64 4096 (@BD01.combine routes 32 32 4096 piece04096 piece04128) (@BD01.combine routes 32 32 4160 piece04160 piece04192)) (@BD01.combine routes 64 64 4224 (@BD01.combine routes 32 32 4224 piece04224 piece04256) (@BD01.combine routes 32 32 4288 piece04288 piece04320)))

end BinaryDeletion.BD03
