module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece28928 : BD01.scan routes 32 28928 = true := by decide +kernel
private theorem piece28960 : BD01.scan routes 32 28960 = true := by decide +kernel
private theorem piece28992 : BD01.scan routes 32 28992 = true := by decide +kernel
private theorem piece29024 : BD01.scan routes 32 29024 = true := by decide +kernel
private theorem piece29056 : BD01.scan routes 32 29056 = true := by decide +kernel
private theorem piece29088 : BD01.scan routes 32 29088 = true := by decide +kernel
private theorem piece29120 : BD01.scan routes 32 29120 = true := by decide +kernel
private theorem piece29152 : BD01.scan routes 32 29152 = true := by decide +kernel

theorem checkRoutes28928 : BD01.scan routes 256 28928 = true :=
  (@BD01.combine routes 128 128 28928 (@BD01.combine routes 64 64 28928 (@BD01.combine routes 32 32 28928 piece28928 piece28960) (@BD01.combine routes 32 32 28992 piece28992 piece29024)) (@BD01.combine routes 64 64 29056 (@BD01.combine routes 32 32 29056 piece29056 piece29088) (@BD01.combine routes 32 32 29120 piece29120 piece29152)))

end BinaryDeletion.BD05
