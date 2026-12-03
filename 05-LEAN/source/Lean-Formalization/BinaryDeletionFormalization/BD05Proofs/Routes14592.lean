module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece14592 : BD01.scan routes 32 14592 = true := by decide +kernel
private theorem piece14624 : BD01.scan routes 32 14624 = true := by decide +kernel
private theorem piece14656 : BD01.scan routes 32 14656 = true := by decide +kernel
private theorem piece14688 : BD01.scan routes 32 14688 = true := by decide +kernel
private theorem piece14720 : BD01.scan routes 32 14720 = true := by decide +kernel
private theorem piece14752 : BD01.scan routes 32 14752 = true := by decide +kernel
private theorem piece14784 : BD01.scan routes 32 14784 = true := by decide +kernel
private theorem piece14816 : BD01.scan routes 32 14816 = true := by decide +kernel

theorem checkRoutes14592 : BD01.scan routes 256 14592 = true :=
  (@BD01.combine routes 128 128 14592 (@BD01.combine routes 64 64 14592 (@BD01.combine routes 32 32 14592 piece14592 piece14624) (@BD01.combine routes 32 32 14656 piece14656 piece14688)) (@BD01.combine routes 64 64 14720 (@BD01.combine routes 32 32 14720 piece14720 piece14752) (@BD01.combine routes 32 32 14784 piece14784 piece14816)))

end BinaryDeletion.BD05
