module

public import BinaryDeletionFormalization.BD03Data

public section
namespace BinaryDeletion.BD03

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece04864 : BD01.scan routes 32 4864 = true := by decide +kernel
private theorem piece04896 : BD01.scan routes 32 4896 = true := by decide +kernel
private theorem piece04928 : BD01.scan routes 32 4928 = true := by decide +kernel
private theorem piece04960 : BD01.scan routes 32 4960 = true := by decide +kernel
private theorem piece04992 : BD01.scan routes 32 4992 = true := by decide +kernel
private theorem piece05024 : BD01.scan routes 32 5024 = true := by decide +kernel
private theorem piece05056 : BD01.scan routes 32 5056 = true := by decide +kernel
private theorem piece05088 : BD01.scan routes 32 5088 = true := by decide +kernel

theorem checkRoutes04864 : BD01.scan routes 256 4864 = true :=
  (@BD01.combine routes 128 128 4864 (@BD01.combine routes 64 64 4864 (@BD01.combine routes 32 32 4864 piece04864 piece04896) (@BD01.combine routes 32 32 4928 piece04928 piece04960)) (@BD01.combine routes 64 64 4992 (@BD01.combine routes 32 32 4992 piece04992 piece05024) (@BD01.combine routes 32 32 5056 piece05056 piece05088)))

end BinaryDeletion.BD03
