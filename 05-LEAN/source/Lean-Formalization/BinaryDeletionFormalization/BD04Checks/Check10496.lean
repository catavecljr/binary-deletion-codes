module

public import BinaryDeletionFormalization.BD04Weights

public section
namespace BinaryDeletion.BD04

set_option maxRecDepth 24000
set_option maxHeartbeats 0

private theorem slice10496 : BD01.scan qualifies 32 10496 = true := by decide +kernel
private theorem slice10528 : BD01.scan qualifies 32 10528 = true := by decide +kernel
private theorem slice10560 : BD01.scan qualifies 32 10560 = true := by decide +kernel
private theorem slice10592 : BD01.scan qualifies 32 10592 = true := by decide +kernel
private theorem slice10624 : BD01.scan qualifies 32 10624 = true := by decide +kernel
private theorem slice10656 : BD01.scan qualifies 32 10656 = true := by decide +kernel
private theorem slice10688 : BD01.scan qualifies 32 10688 = true := by decide +kernel
private theorem slice10720 : BD01.scan qualifies 32 10720 = true := by decide +kernel

theorem check10496 : BD01.scan qualifies 256 10496 = true :=
  (@BD01.combine qualifies 128 128 10496 (@BD01.combine qualifies 64 64 10496 (@BD01.combine qualifies 32 32 10496 slice10496 slice10528) (@BD01.combine qualifies 32 32 10560 slice10560 slice10592)) (@BD01.combine qualifies 64 64 10624 (@BD01.combine qualifies 32 32 10624 slice10624 slice10656) (@BD01.combine qualifies 32 32 10688 slice10688 slice10720)))

end BinaryDeletion.BD04
