module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece14336 : BD01.scan routes 32 14336 = true := by decide +kernel
private theorem piece14368 : BD01.scan routes 32 14368 = true := by decide +kernel
private theorem piece14400 : BD01.scan routes 32 14400 = true := by decide +kernel
private theorem piece14432 : BD01.scan routes 32 14432 = true := by decide +kernel
private theorem piece14464 : BD01.scan routes 32 14464 = true := by decide +kernel
private theorem piece14496 : BD01.scan routes 32 14496 = true := by decide +kernel
private theorem piece14528 : BD01.scan routes 32 14528 = true := by decide +kernel
private theorem piece14560 : BD01.scan routes 32 14560 = true := by decide +kernel

theorem checkRoutes14336 : BD01.scan routes 256 14336 = true :=
  (@BD01.combine routes 128 128 14336 (@BD01.combine routes 64 64 14336 (@BD01.combine routes 32 32 14336 piece14336 piece14368) (@BD01.combine routes 32 32 14400 piece14400 piece14432)) (@BD01.combine routes 64 64 14464 (@BD01.combine routes 32 32 14464 piece14464 piece14496) (@BD01.combine routes 32 32 14528 piece14528 piece14560)))

end BinaryDeletion.BD05
