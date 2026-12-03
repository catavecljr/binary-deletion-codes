module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece15616 : BD01.scan routes 32 15616 = true := by decide +kernel
private theorem piece15648 : BD01.scan routes 32 15648 = true := by decide +kernel
private theorem piece15680 : BD01.scan routes 32 15680 = true := by decide +kernel
private theorem piece15712 : BD01.scan routes 32 15712 = true := by decide +kernel
private theorem piece15744 : BD01.scan routes 32 15744 = true := by decide +kernel
private theorem piece15776 : BD01.scan routes 32 15776 = true := by decide +kernel
private theorem piece15808 : BD01.scan routes 32 15808 = true := by decide +kernel
private theorem piece15840 : BD01.scan routes 32 15840 = true := by decide +kernel

theorem checkRoutes15616 : BD01.scan routes 256 15616 = true :=
  (@BD01.combine routes 128 128 15616 (@BD01.combine routes 64 64 15616 (@BD01.combine routes 32 32 15616 piece15616 piece15648) (@BD01.combine routes 32 32 15680 piece15680 piece15712)) (@BD01.combine routes 64 64 15744 (@BD01.combine routes 32 32 15744 piece15744 piece15776) (@BD01.combine routes 32 32 15808 piece15808 piece15840)))

end BinaryDeletion.BD05
