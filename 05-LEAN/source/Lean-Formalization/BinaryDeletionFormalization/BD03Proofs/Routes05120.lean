module

public import BinaryDeletionFormalization.BD03Data

public section
namespace BinaryDeletion.BD03

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece05120 : BD01.scan routes 32 5120 = true := by decide +kernel
private theorem piece05152 : BD01.scan routes 32 5152 = true := by decide +kernel
private theorem piece05184 : BD01.scan routes 32 5184 = true := by decide +kernel
private theorem piece05216 : BD01.scan routes 32 5216 = true := by decide +kernel
private theorem piece05248 : BD01.scan routes 32 5248 = true := by decide +kernel
private theorem piece05280 : BD01.scan routes 32 5280 = true := by decide +kernel
private theorem piece05312 : BD01.scan routes 32 5312 = true := by decide +kernel
private theorem piece05344 : BD01.scan routes 32 5344 = true := by decide +kernel

theorem checkRoutes05120 : BD01.scan routes 256 5120 = true :=
  (@BD01.combine routes 128 128 5120 (@BD01.combine routes 64 64 5120 (@BD01.combine routes 32 32 5120 piece05120 piece05152) (@BD01.combine routes 32 32 5184 piece05184 piece05216)) (@BD01.combine routes 64 64 5248 (@BD01.combine routes 32 32 5248 piece05248 piece05280) (@BD01.combine routes 32 32 5312 piece05312 piece05344)))

end BinaryDeletion.BD03
