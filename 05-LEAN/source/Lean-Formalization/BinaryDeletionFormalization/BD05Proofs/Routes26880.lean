module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece26880 : BD01.scan routes 32 26880 = true := by decide +kernel
private theorem piece26912 : BD01.scan routes 32 26912 = true := by decide +kernel
private theorem piece26944 : BD01.scan routes 32 26944 = true := by decide +kernel
private theorem piece26976 : BD01.scan routes 32 26976 = true := by decide +kernel
private theorem piece27008 : BD01.scan routes 32 27008 = true := by decide +kernel
private theorem piece27040 : BD01.scan routes 32 27040 = true := by decide +kernel
private theorem piece27072 : BD01.scan routes 32 27072 = true := by decide +kernel
private theorem piece27104 : BD01.scan routes 32 27104 = true := by decide +kernel

theorem checkRoutes26880 : BD01.scan routes 256 26880 = true :=
  (@BD01.combine routes 128 128 26880 (@BD01.combine routes 64 64 26880 (@BD01.combine routes 32 32 26880 piece26880 piece26912) (@BD01.combine routes 32 32 26944 piece26944 piece26976)) (@BD01.combine routes 64 64 27008 (@BD01.combine routes 32 32 27008 piece27008 piece27040) (@BD01.combine routes 32 32 27072 piece27072 piece27104)))

end BinaryDeletion.BD05
