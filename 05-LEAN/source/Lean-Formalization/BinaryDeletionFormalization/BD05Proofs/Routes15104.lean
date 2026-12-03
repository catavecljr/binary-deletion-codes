module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece15104 : BD01.scan routes 32 15104 = true := by decide +kernel
private theorem piece15136 : BD01.scan routes 32 15136 = true := by decide +kernel
private theorem piece15168 : BD01.scan routes 32 15168 = true := by decide +kernel
private theorem piece15200 : BD01.scan routes 32 15200 = true := by decide +kernel
private theorem piece15232 : BD01.scan routes 32 15232 = true := by decide +kernel
private theorem piece15264 : BD01.scan routes 32 15264 = true := by decide +kernel
private theorem piece15296 : BD01.scan routes 32 15296 = true := by decide +kernel
private theorem piece15328 : BD01.scan routes 32 15328 = true := by decide +kernel

theorem checkRoutes15104 : BD01.scan routes 256 15104 = true :=
  (@BD01.combine routes 128 128 15104 (@BD01.combine routes 64 64 15104 (@BD01.combine routes 32 32 15104 piece15104 piece15136) (@BD01.combine routes 32 32 15168 piece15168 piece15200)) (@BD01.combine routes 64 64 15232 (@BD01.combine routes 32 32 15232 piece15232 piece15264) (@BD01.combine routes 32 32 15296 piece15296 piece15328)))

end BinaryDeletion.BD05
