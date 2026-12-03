module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece16384 : BD01.scan routes 32 16384 = true := by decide +kernel
private theorem piece16416 : BD01.scan routes 32 16416 = true := by decide +kernel
private theorem piece16448 : BD01.scan routes 32 16448 = true := by decide +kernel
private theorem piece16480 : BD01.scan routes 32 16480 = true := by decide +kernel
private theorem piece16512 : BD01.scan routes 32 16512 = true := by decide +kernel
private theorem piece16544 : BD01.scan routes 32 16544 = true := by decide +kernel
private theorem piece16576 : BD01.scan routes 32 16576 = true := by decide +kernel
private theorem piece16608 : BD01.scan routes 32 16608 = true := by decide +kernel

theorem checkRoutes16384 : BD01.scan routes 256 16384 = true :=
  (@BD01.combine routes 128 128 16384 (@BD01.combine routes 64 64 16384 (@BD01.combine routes 32 32 16384 piece16384 piece16416) (@BD01.combine routes 32 32 16448 piece16448 piece16480)) (@BD01.combine routes 64 64 16512 (@BD01.combine routes 32 32 16512 piece16512 piece16544) (@BD01.combine routes 32 32 16576 piece16576 piece16608)))

end BinaryDeletion.BD05
