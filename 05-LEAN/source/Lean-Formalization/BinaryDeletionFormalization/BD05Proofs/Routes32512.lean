module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece32512 : BD01.scan routes 32 32512 = true := by decide +kernel
private theorem piece32544 : BD01.scan routes 32 32544 = true := by decide +kernel
private theorem piece32576 : BD01.scan routes 32 32576 = true := by decide +kernel
private theorem piece32608 : BD01.scan routes 32 32608 = true := by decide +kernel
private theorem piece32640 : BD01.scan routes 32 32640 = true := by decide +kernel
private theorem piece32672 : BD01.scan routes 32 32672 = true := by decide +kernel
private theorem piece32704 : BD01.scan routes 32 32704 = true := by decide +kernel
private theorem piece32736 : BD01.scan routes 32 32736 = true := by decide +kernel

theorem checkRoutes32512 : BD01.scan routes 256 32512 = true :=
  (@BD01.combine routes 128 128 32512 (@BD01.combine routes 64 64 32512 (@BD01.combine routes 32 32 32512 piece32512 piece32544) (@BD01.combine routes 32 32 32576 piece32576 piece32608)) (@BD01.combine routes 64 64 32640 (@BD01.combine routes 32 32 32640 piece32640 piece32672) (@BD01.combine routes 32 32 32704 piece32704 piece32736)))

end BinaryDeletion.BD05
