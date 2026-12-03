module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece23552 : BD01.scan routes 32 23552 = true := by decide +kernel
private theorem piece23584 : BD01.scan routes 32 23584 = true := by decide +kernel
private theorem piece23616 : BD01.scan routes 32 23616 = true := by decide +kernel
private theorem piece23648 : BD01.scan routes 32 23648 = true := by decide +kernel
private theorem piece23680 : BD01.scan routes 32 23680 = true := by decide +kernel
private theorem piece23712 : BD01.scan routes 32 23712 = true := by decide +kernel
private theorem piece23744 : BD01.scan routes 32 23744 = true := by decide +kernel
private theorem piece23776 : BD01.scan routes 32 23776 = true := by decide +kernel

theorem checkRoutes23552 : BD01.scan routes 256 23552 = true :=
  (@BD01.combine routes 128 128 23552 (@BD01.combine routes 64 64 23552 (@BD01.combine routes 32 32 23552 piece23552 piece23584) (@BD01.combine routes 32 32 23616 piece23616 piece23648)) (@BD01.combine routes 64 64 23680 (@BD01.combine routes 32 32 23680 piece23680 piece23712) (@BD01.combine routes 32 32 23744 piece23744 piece23776)))

end BinaryDeletion.BD05
