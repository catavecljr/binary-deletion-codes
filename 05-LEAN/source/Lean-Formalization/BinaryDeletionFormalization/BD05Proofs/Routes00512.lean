module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece00512 : BD01.scan routes 32 512 = true := by decide +kernel
private theorem piece00544 : BD01.scan routes 32 544 = true := by decide +kernel
private theorem piece00576 : BD01.scan routes 32 576 = true := by decide +kernel
private theorem piece00608 : BD01.scan routes 32 608 = true := by decide +kernel
private theorem piece00640 : BD01.scan routes 32 640 = true := by decide +kernel
private theorem piece00672 : BD01.scan routes 32 672 = true := by decide +kernel
private theorem piece00704 : BD01.scan routes 32 704 = true := by decide +kernel
private theorem piece00736 : BD01.scan routes 32 736 = true := by decide +kernel

theorem checkRoutes00512 : BD01.scan routes 256 512 = true :=
  (@BD01.combine routes 128 128 512 (@BD01.combine routes 64 64 512 (@BD01.combine routes 32 32 512 piece00512 piece00544) (@BD01.combine routes 32 32 576 piece00576 piece00608)) (@BD01.combine routes 64 64 640 (@BD01.combine routes 32 32 640 piece00640 piece00672) (@BD01.combine routes 32 32 704 piece00704 piece00736)))

end BinaryDeletion.BD05
