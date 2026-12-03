module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece16640 : BD01.scan routes 32 16640 = true := by decide +kernel
private theorem piece16672 : BD01.scan routes 32 16672 = true := by decide +kernel
private theorem piece16704 : BD01.scan routes 32 16704 = true := by decide +kernel
private theorem piece16736 : BD01.scan routes 32 16736 = true := by decide +kernel
private theorem piece16768 : BD01.scan routes 32 16768 = true := by decide +kernel
private theorem piece16800 : BD01.scan routes 32 16800 = true := by decide +kernel
private theorem piece16832 : BD01.scan routes 32 16832 = true := by decide +kernel
private theorem piece16864 : BD01.scan routes 32 16864 = true := by decide +kernel

theorem checkRoutes16640 : BD01.scan routes 256 16640 = true :=
  (@BD01.combine routes 128 128 16640 (@BD01.combine routes 64 64 16640 (@BD01.combine routes 32 32 16640 piece16640 piece16672) (@BD01.combine routes 32 32 16704 piece16704 piece16736)) (@BD01.combine routes 64 64 16768 (@BD01.combine routes 32 32 16768 piece16768 piece16800) (@BD01.combine routes 32 32 16832 piece16832 piece16864)))

end BinaryDeletion.BD05
