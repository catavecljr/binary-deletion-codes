module

public import BinaryDeletionFormalization.BD04Weights

public section
namespace BinaryDeletion.BD04

set_option maxRecDepth 24000
set_option maxHeartbeats 0

private theorem slice14336 : BD01.scan qualifies 32 14336 = true := by decide +kernel
private theorem slice14368 : BD01.scan qualifies 32 14368 = true := by decide +kernel
private theorem slice14400 : BD01.scan qualifies 32 14400 = true := by decide +kernel
private theorem slice14432 : BD01.scan qualifies 32 14432 = true := by decide +kernel
private theorem slice14464 : BD01.scan qualifies 32 14464 = true := by decide +kernel
private theorem slice14496 : BD01.scan qualifies 32 14496 = true := by decide +kernel
private theorem slice14528 : BD01.scan qualifies 32 14528 = true := by decide +kernel
private theorem slice14560 : BD01.scan qualifies 32 14560 = true := by decide +kernel

theorem check14336 : BD01.scan qualifies 256 14336 = true :=
  (@BD01.combine qualifies 128 128 14336 (@BD01.combine qualifies 64 64 14336 (@BD01.combine qualifies 32 32 14336 slice14336 slice14368) (@BD01.combine qualifies 32 32 14400 slice14400 slice14432)) (@BD01.combine qualifies 64 64 14464 (@BD01.combine qualifies 32 32 14464 slice14464 slice14496) (@BD01.combine qualifies 32 32 14528 slice14528 slice14560)))

end BinaryDeletion.BD04
