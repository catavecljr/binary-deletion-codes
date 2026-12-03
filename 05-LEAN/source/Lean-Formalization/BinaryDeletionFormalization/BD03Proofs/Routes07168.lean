module

public import BinaryDeletionFormalization.BD03Data

public section
namespace BinaryDeletion.BD03

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece07168 : BD01.scan routes 32 7168 = true := by decide +kernel
private theorem piece07200 : BD01.scan routes 32 7200 = true := by decide +kernel
private theorem piece07232 : BD01.scan routes 32 7232 = true := by decide +kernel
private theorem piece07264 : BD01.scan routes 32 7264 = true := by decide +kernel
private theorem piece07296 : BD01.scan routes 32 7296 = true := by decide +kernel
private theorem piece07328 : BD01.scan routes 32 7328 = true := by decide +kernel
private theorem piece07360 : BD01.scan routes 32 7360 = true := by decide +kernel
private theorem piece07392 : BD01.scan routes 32 7392 = true := by decide +kernel

theorem checkRoutes07168 : BD01.scan routes 256 7168 = true :=
  (@BD01.combine routes 128 128 7168 (@BD01.combine routes 64 64 7168 (@BD01.combine routes 32 32 7168 piece07168 piece07200) (@BD01.combine routes 32 32 7232 piece07232 piece07264)) (@BD01.combine routes 64 64 7296 (@BD01.combine routes 32 32 7296 piece07296 piece07328) (@BD01.combine routes 32 32 7360 piece07360 piece07392)))

end BinaryDeletion.BD03
