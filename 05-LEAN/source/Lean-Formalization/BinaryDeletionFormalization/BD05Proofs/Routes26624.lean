module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece26624 : BD01.scan routes 32 26624 = true := by decide +kernel
private theorem piece26656 : BD01.scan routes 32 26656 = true := by decide +kernel
private theorem piece26688 : BD01.scan routes 32 26688 = true := by decide +kernel
private theorem piece26720 : BD01.scan routes 32 26720 = true := by decide +kernel
private theorem piece26752 : BD01.scan routes 32 26752 = true := by decide +kernel
private theorem piece26784 : BD01.scan routes 32 26784 = true := by decide +kernel
private theorem piece26816 : BD01.scan routes 32 26816 = true := by decide +kernel
private theorem piece26848 : BD01.scan routes 32 26848 = true := by decide +kernel

theorem checkRoutes26624 : BD01.scan routes 256 26624 = true :=
  (@BD01.combine routes 128 128 26624 (@BD01.combine routes 64 64 26624 (@BD01.combine routes 32 32 26624 piece26624 piece26656) (@BD01.combine routes 32 32 26688 piece26688 piece26720)) (@BD01.combine routes 64 64 26752 (@BD01.combine routes 32 32 26752 piece26752 piece26784) (@BD01.combine routes 32 32 26816 piece26816 piece26848)))

end BinaryDeletion.BD05
