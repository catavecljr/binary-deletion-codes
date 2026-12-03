module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece22528 : BD01.scan routes 32 22528 = true := by decide +kernel
private theorem piece22560 : BD01.scan routes 32 22560 = true := by decide +kernel
private theorem piece22592 : BD01.scan routes 32 22592 = true := by decide +kernel
private theorem piece22624 : BD01.scan routes 32 22624 = true := by decide +kernel
private theorem piece22656 : BD01.scan routes 32 22656 = true := by decide +kernel
private theorem piece22688 : BD01.scan routes 32 22688 = true := by decide +kernel
private theorem piece22720 : BD01.scan routes 32 22720 = true := by decide +kernel
private theorem piece22752 : BD01.scan routes 32 22752 = true := by decide +kernel

theorem checkRoutes22528 : BD01.scan routes 256 22528 = true :=
  (@BD01.combine routes 128 128 22528 (@BD01.combine routes 64 64 22528 (@BD01.combine routes 32 32 22528 piece22528 piece22560) (@BD01.combine routes 32 32 22592 piece22592 piece22624)) (@BD01.combine routes 64 64 22656 (@BD01.combine routes 32 32 22656 piece22656 piece22688) (@BD01.combine routes 32 32 22720 piece22720 piece22752)))

end BinaryDeletion.BD05
