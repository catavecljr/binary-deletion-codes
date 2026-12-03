module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece10752 : BD01.scan routes 32 10752 = true := by decide +kernel
private theorem piece10784 : BD01.scan routes 32 10784 = true := by decide +kernel
private theorem piece10816 : BD01.scan routes 32 10816 = true := by decide +kernel
private theorem piece10848 : BD01.scan routes 32 10848 = true := by decide +kernel
private theorem piece10880 : BD01.scan routes 32 10880 = true := by decide +kernel
private theorem piece10912 : BD01.scan routes 32 10912 = true := by decide +kernel
private theorem piece10944 : BD01.scan routes 32 10944 = true := by decide +kernel
private theorem piece10976 : BD01.scan routes 32 10976 = true := by decide +kernel

theorem checkRoutes10752 : BD01.scan routes 256 10752 = true :=
  (@BD01.combine routes 128 128 10752 (@BD01.combine routes 64 64 10752 (@BD01.combine routes 32 32 10752 piece10752 piece10784) (@BD01.combine routes 32 32 10816 piece10816 piece10848)) (@BD01.combine routes 64 64 10880 (@BD01.combine routes 32 32 10880 piece10880 piece10912) (@BD01.combine routes 32 32 10944 piece10944 piece10976)))

end BinaryDeletion.BD05
