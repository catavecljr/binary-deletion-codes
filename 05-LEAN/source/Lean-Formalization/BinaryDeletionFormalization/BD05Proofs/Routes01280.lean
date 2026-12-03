module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece01280 : BD01.scan routes 32 1280 = true := by decide +kernel
private theorem piece01312 : BD01.scan routes 32 1312 = true := by decide +kernel
private theorem piece01344 : BD01.scan routes 32 1344 = true := by decide +kernel
private theorem piece01376 : BD01.scan routes 32 1376 = true := by decide +kernel
private theorem piece01408 : BD01.scan routes 32 1408 = true := by decide +kernel
private theorem piece01440 : BD01.scan routes 32 1440 = true := by decide +kernel
private theorem piece01472 : BD01.scan routes 32 1472 = true := by decide +kernel
private theorem piece01504 : BD01.scan routes 32 1504 = true := by decide +kernel

theorem checkRoutes01280 : BD01.scan routes 256 1280 = true :=
  (@BD01.combine routes 128 128 1280 (@BD01.combine routes 64 64 1280 (@BD01.combine routes 32 32 1280 piece01280 piece01312) (@BD01.combine routes 32 32 1344 piece01344 piece01376)) (@BD01.combine routes 64 64 1408 (@BD01.combine routes 32 32 1408 piece01408 piece01440) (@BD01.combine routes 32 32 1472 piece01472 piece01504)))

end BinaryDeletion.BD05
