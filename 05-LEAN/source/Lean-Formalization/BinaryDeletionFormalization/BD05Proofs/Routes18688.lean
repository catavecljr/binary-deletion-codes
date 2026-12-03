module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece18688 : BD01.scan routes 32 18688 = true := by decide +kernel
private theorem piece18720 : BD01.scan routes 32 18720 = true := by decide +kernel
private theorem piece18752 : BD01.scan routes 32 18752 = true := by decide +kernel
private theorem piece18784 : BD01.scan routes 32 18784 = true := by decide +kernel
private theorem piece18816 : BD01.scan routes 32 18816 = true := by decide +kernel
private theorem piece18848 : BD01.scan routes 32 18848 = true := by decide +kernel
private theorem piece18880 : BD01.scan routes 32 18880 = true := by decide +kernel
private theorem piece18912 : BD01.scan routes 32 18912 = true := by decide +kernel

theorem checkRoutes18688 : BD01.scan routes 256 18688 = true :=
  (@BD01.combine routes 128 128 18688 (@BD01.combine routes 64 64 18688 (@BD01.combine routes 32 32 18688 piece18688 piece18720) (@BD01.combine routes 32 32 18752 piece18752 piece18784)) (@BD01.combine routes 64 64 18816 (@BD01.combine routes 32 32 18816 piece18816 piece18848) (@BD01.combine routes 32 32 18880 piece18880 piece18912)))

end BinaryDeletion.BD05
