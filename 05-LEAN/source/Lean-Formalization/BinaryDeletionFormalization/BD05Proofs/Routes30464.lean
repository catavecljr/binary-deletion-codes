module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece30464 : BD01.scan routes 32 30464 = true := by decide +kernel
private theorem piece30496 : BD01.scan routes 32 30496 = true := by decide +kernel
private theorem piece30528 : BD01.scan routes 32 30528 = true := by decide +kernel
private theorem piece30560 : BD01.scan routes 32 30560 = true := by decide +kernel
private theorem piece30592 : BD01.scan routes 32 30592 = true := by decide +kernel
private theorem piece30624 : BD01.scan routes 32 30624 = true := by decide +kernel
private theorem piece30656 : BD01.scan routes 32 30656 = true := by decide +kernel
private theorem piece30688 : BD01.scan routes 32 30688 = true := by decide +kernel

theorem checkRoutes30464 : BD01.scan routes 256 30464 = true :=
  (@BD01.combine routes 128 128 30464 (@BD01.combine routes 64 64 30464 (@BD01.combine routes 32 32 30464 piece30464 piece30496) (@BD01.combine routes 32 32 30528 piece30528 piece30560)) (@BD01.combine routes 64 64 30592 (@BD01.combine routes 32 32 30592 piece30592 piece30624) (@BD01.combine routes 32 32 30656 piece30656 piece30688)))

end BinaryDeletion.BD05
