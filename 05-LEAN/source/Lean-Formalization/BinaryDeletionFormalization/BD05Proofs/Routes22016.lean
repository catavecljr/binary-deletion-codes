module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece22016 : BD01.scan routes 32 22016 = true := by decide +kernel
private theorem piece22048 : BD01.scan routes 32 22048 = true := by decide +kernel
private theorem piece22080 : BD01.scan routes 32 22080 = true := by decide +kernel
private theorem piece22112 : BD01.scan routes 32 22112 = true := by decide +kernel
private theorem piece22144 : BD01.scan routes 32 22144 = true := by decide +kernel
private theorem piece22176 : BD01.scan routes 32 22176 = true := by decide +kernel
private theorem piece22208 : BD01.scan routes 32 22208 = true := by decide +kernel
private theorem piece22240 : BD01.scan routes 32 22240 = true := by decide +kernel

theorem checkRoutes22016 : BD01.scan routes 256 22016 = true :=
  (@BD01.combine routes 128 128 22016 (@BD01.combine routes 64 64 22016 (@BD01.combine routes 32 32 22016 piece22016 piece22048) (@BD01.combine routes 32 32 22080 piece22080 piece22112)) (@BD01.combine routes 64 64 22144 (@BD01.combine routes 32 32 22144 piece22144 piece22176) (@BD01.combine routes 32 32 22208 piece22208 piece22240)))

end BinaryDeletion.BD05
