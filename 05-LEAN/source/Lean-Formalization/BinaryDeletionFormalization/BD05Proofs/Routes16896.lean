module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece16896 : BD01.scan routes 32 16896 = true := by decide +kernel
private theorem piece16928 : BD01.scan routes 32 16928 = true := by decide +kernel
private theorem piece16960 : BD01.scan routes 32 16960 = true := by decide +kernel
private theorem piece16992 : BD01.scan routes 32 16992 = true := by decide +kernel
private theorem piece17024 : BD01.scan routes 32 17024 = true := by decide +kernel
private theorem piece17056 : BD01.scan routes 32 17056 = true := by decide +kernel
private theorem piece17088 : BD01.scan routes 32 17088 = true := by decide +kernel
private theorem piece17120 : BD01.scan routes 32 17120 = true := by decide +kernel

theorem checkRoutes16896 : BD01.scan routes 256 16896 = true :=
  (@BD01.combine routes 128 128 16896 (@BD01.combine routes 64 64 16896 (@BD01.combine routes 32 32 16896 piece16896 piece16928) (@BD01.combine routes 32 32 16960 piece16960 piece16992)) (@BD01.combine routes 64 64 17024 (@BD01.combine routes 32 32 17024 piece17024 piece17056) (@BD01.combine routes 32 32 17088 piece17088 piece17120)))

end BinaryDeletion.BD05
