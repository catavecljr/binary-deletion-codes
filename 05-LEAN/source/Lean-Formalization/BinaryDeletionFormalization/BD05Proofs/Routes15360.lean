module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece15360 : BD01.scan routes 32 15360 = true := by decide +kernel
private theorem piece15392 : BD01.scan routes 32 15392 = true := by decide +kernel
private theorem piece15424 : BD01.scan routes 32 15424 = true := by decide +kernel
private theorem piece15456 : BD01.scan routes 32 15456 = true := by decide +kernel
private theorem piece15488 : BD01.scan routes 32 15488 = true := by decide +kernel
private theorem piece15520 : BD01.scan routes 32 15520 = true := by decide +kernel
private theorem piece15552 : BD01.scan routes 32 15552 = true := by decide +kernel
private theorem piece15584 : BD01.scan routes 32 15584 = true := by decide +kernel

theorem checkRoutes15360 : BD01.scan routes 256 15360 = true :=
  (@BD01.combine routes 128 128 15360 (@BD01.combine routes 64 64 15360 (@BD01.combine routes 32 32 15360 piece15360 piece15392) (@BD01.combine routes 32 32 15424 piece15424 piece15456)) (@BD01.combine routes 64 64 15488 (@BD01.combine routes 32 32 15488 piece15488 piece15520) (@BD01.combine routes 32 32 15552 piece15552 piece15584)))

end BinaryDeletion.BD05
