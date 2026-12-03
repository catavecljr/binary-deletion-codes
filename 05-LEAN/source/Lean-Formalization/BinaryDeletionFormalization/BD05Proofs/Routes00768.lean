module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece00768 : BD01.scan routes 32 768 = true := by decide +kernel
private theorem piece00800 : BD01.scan routes 32 800 = true := by decide +kernel
private theorem piece00832 : BD01.scan routes 32 832 = true := by decide +kernel
private theorem piece00864 : BD01.scan routes 32 864 = true := by decide +kernel
private theorem piece00896 : BD01.scan routes 32 896 = true := by decide +kernel
private theorem piece00928 : BD01.scan routes 32 928 = true := by decide +kernel
private theorem piece00960 : BD01.scan routes 32 960 = true := by decide +kernel
private theorem piece00992 : BD01.scan routes 32 992 = true := by decide +kernel

theorem checkRoutes00768 : BD01.scan routes 256 768 = true :=
  (@BD01.combine routes 128 128 768 (@BD01.combine routes 64 64 768 (@BD01.combine routes 32 32 768 piece00768 piece00800) (@BD01.combine routes 32 32 832 piece00832 piece00864)) (@BD01.combine routes 64 64 896 (@BD01.combine routes 32 32 896 piece00896 piece00928) (@BD01.combine routes 32 32 960 piece00960 piece00992)))

end BinaryDeletion.BD05
