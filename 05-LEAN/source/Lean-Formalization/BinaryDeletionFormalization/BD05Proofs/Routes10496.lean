module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece10496 : BD01.scan routes 32 10496 = true := by decide +kernel
private theorem piece10528 : BD01.scan routes 32 10528 = true := by decide +kernel
private theorem piece10560 : BD01.scan routes 32 10560 = true := by decide +kernel
private theorem piece10592 : BD01.scan routes 32 10592 = true := by decide +kernel
private theorem piece10624 : BD01.scan routes 32 10624 = true := by decide +kernel
private theorem piece10656 : BD01.scan routes 32 10656 = true := by decide +kernel
private theorem piece10688 : BD01.scan routes 32 10688 = true := by decide +kernel
private theorem piece10720 : BD01.scan routes 32 10720 = true := by decide +kernel

theorem checkRoutes10496 : BD01.scan routes 256 10496 = true :=
  (@BD01.combine routes 128 128 10496 (@BD01.combine routes 64 64 10496 (@BD01.combine routes 32 32 10496 piece10496 piece10528) (@BD01.combine routes 32 32 10560 piece10560 piece10592)) (@BD01.combine routes 64 64 10624 (@BD01.combine routes 32 32 10624 piece10624 piece10656) (@BD01.combine routes 32 32 10688 piece10688 piece10720)))

end BinaryDeletion.BD05
