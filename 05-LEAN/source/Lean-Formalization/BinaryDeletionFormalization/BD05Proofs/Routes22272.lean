module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece22272 : BD01.scan routes 32 22272 = true := by decide +kernel
private theorem piece22304 : BD01.scan routes 32 22304 = true := by decide +kernel
private theorem piece22336 : BD01.scan routes 32 22336 = true := by decide +kernel
private theorem piece22368 : BD01.scan routes 32 22368 = true := by decide +kernel
private theorem piece22400 : BD01.scan routes 32 22400 = true := by decide +kernel
private theorem piece22432 : BD01.scan routes 32 22432 = true := by decide +kernel
private theorem piece22464 : BD01.scan routes 32 22464 = true := by decide +kernel
private theorem piece22496 : BD01.scan routes 32 22496 = true := by decide +kernel

theorem checkRoutes22272 : BD01.scan routes 256 22272 = true :=
  (@BD01.combine routes 128 128 22272 (@BD01.combine routes 64 64 22272 (@BD01.combine routes 32 32 22272 piece22272 piece22304) (@BD01.combine routes 32 32 22336 piece22336 piece22368)) (@BD01.combine routes 64 64 22400 (@BD01.combine routes 32 32 22400 piece22400 piece22432) (@BD01.combine routes 32 32 22464 piece22464 piece22496)))

end BinaryDeletion.BD05
