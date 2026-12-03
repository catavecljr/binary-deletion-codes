module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece18432 : BD01.scan routes 32 18432 = true := by decide +kernel
private theorem piece18464 : BD01.scan routes 32 18464 = true := by decide +kernel
private theorem piece18496 : BD01.scan routes 32 18496 = true := by decide +kernel
private theorem piece18528 : BD01.scan routes 32 18528 = true := by decide +kernel
private theorem piece18560 : BD01.scan routes 32 18560 = true := by decide +kernel
private theorem piece18592 : BD01.scan routes 32 18592 = true := by decide +kernel
private theorem piece18624 : BD01.scan routes 32 18624 = true := by decide +kernel
private theorem piece18656 : BD01.scan routes 32 18656 = true := by decide +kernel

theorem checkRoutes18432 : BD01.scan routes 256 18432 = true :=
  (@BD01.combine routes 128 128 18432 (@BD01.combine routes 64 64 18432 (@BD01.combine routes 32 32 18432 piece18432 piece18464) (@BD01.combine routes 32 32 18496 piece18496 piece18528)) (@BD01.combine routes 64 64 18560 (@BD01.combine routes 32 32 18560 piece18560 piece18592) (@BD01.combine routes 32 32 18624 piece18624 piece18656)))

end BinaryDeletion.BD05
