module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece11264 : BD01.scan routes 32 11264 = true := by decide +kernel
private theorem piece11296 : BD01.scan routes 32 11296 = true := by decide +kernel
private theorem piece11328 : BD01.scan routes 32 11328 = true := by decide +kernel
private theorem piece11360 : BD01.scan routes 32 11360 = true := by decide +kernel
private theorem piece11392 : BD01.scan routes 32 11392 = true := by decide +kernel
private theorem piece11424 : BD01.scan routes 32 11424 = true := by decide +kernel
private theorem piece11456 : BD01.scan routes 32 11456 = true := by decide +kernel
private theorem piece11488 : BD01.scan routes 32 11488 = true := by decide +kernel

theorem checkRoutes11264 : BD01.scan routes 256 11264 = true :=
  (@BD01.combine routes 128 128 11264 (@BD01.combine routes 64 64 11264 (@BD01.combine routes 32 32 11264 piece11264 piece11296) (@BD01.combine routes 32 32 11328 piece11328 piece11360)) (@BD01.combine routes 64 64 11392 (@BD01.combine routes 32 32 11392 piece11392 piece11424) (@BD01.combine routes 32 32 11456 piece11456 piece11488)))

end BinaryDeletion.BD05
