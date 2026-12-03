module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece30720 : BD01.scan routes 32 30720 = true := by decide +kernel
private theorem piece30752 : BD01.scan routes 32 30752 = true := by decide +kernel
private theorem piece30784 : BD01.scan routes 32 30784 = true := by decide +kernel
private theorem piece30816 : BD01.scan routes 32 30816 = true := by decide +kernel
private theorem piece30848 : BD01.scan routes 32 30848 = true := by decide +kernel
private theorem piece30880 : BD01.scan routes 32 30880 = true := by decide +kernel
private theorem piece30912 : BD01.scan routes 32 30912 = true := by decide +kernel
private theorem piece30944 : BD01.scan routes 32 30944 = true := by decide +kernel

theorem checkRoutes30720 : BD01.scan routes 256 30720 = true :=
  (@BD01.combine routes 128 128 30720 (@BD01.combine routes 64 64 30720 (@BD01.combine routes 32 32 30720 piece30720 piece30752) (@BD01.combine routes 32 32 30784 piece30784 piece30816)) (@BD01.combine routes 64 64 30848 (@BD01.combine routes 32 32 30848 piece30848 piece30880) (@BD01.combine routes 32 32 30912 piece30912 piece30944)))

end BinaryDeletion.BD05
