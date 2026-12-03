module

public import BinaryDeletionFormalization.BD03Data

public section
namespace BinaryDeletion.BD03

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece01024 : BD01.scan routes 32 1024 = true := by decide +kernel
private theorem piece01056 : BD01.scan routes 32 1056 = true := by decide +kernel
private theorem piece01088 : BD01.scan routes 32 1088 = true := by decide +kernel
private theorem piece01120 : BD01.scan routes 32 1120 = true := by decide +kernel
private theorem piece01152 : BD01.scan routes 32 1152 = true := by decide +kernel
private theorem piece01184 : BD01.scan routes 32 1184 = true := by decide +kernel
private theorem piece01216 : BD01.scan routes 32 1216 = true := by decide +kernel
private theorem piece01248 : BD01.scan routes 32 1248 = true := by decide +kernel

theorem checkRoutes01024 : BD01.scan routes 256 1024 = true :=
  (@BD01.combine routes 128 128 1024 (@BD01.combine routes 64 64 1024 (@BD01.combine routes 32 32 1024 piece01024 piece01056) (@BD01.combine routes 32 32 1088 piece01088 piece01120)) (@BD01.combine routes 64 64 1152 (@BD01.combine routes 32 32 1152 piece01152 piece01184) (@BD01.combine routes 32 32 1216 piece01216 piece01248)))

end BinaryDeletion.BD03
