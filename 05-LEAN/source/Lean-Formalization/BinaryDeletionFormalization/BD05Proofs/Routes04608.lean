module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece04608 : BD01.scan routes 32 4608 = true := by decide +kernel
private theorem piece04640 : BD01.scan routes 32 4640 = true := by decide +kernel
private theorem piece04672 : BD01.scan routes 32 4672 = true := by decide +kernel
private theorem piece04704 : BD01.scan routes 32 4704 = true := by decide +kernel
private theorem piece04736 : BD01.scan routes 32 4736 = true := by decide +kernel
private theorem piece04768 : BD01.scan routes 32 4768 = true := by decide +kernel
private theorem piece04800 : BD01.scan routes 32 4800 = true := by decide +kernel
private theorem piece04832 : BD01.scan routes 32 4832 = true := by decide +kernel

theorem checkRoutes04608 : BD01.scan routes 256 4608 = true :=
  (@BD01.combine routes 128 128 4608 (@BD01.combine routes 64 64 4608 (@BD01.combine routes 32 32 4608 piece04608 piece04640) (@BD01.combine routes 32 32 4672 piece04672 piece04704)) (@BD01.combine routes 64 64 4736 (@BD01.combine routes 32 32 4736 piece04736 piece04768) (@BD01.combine routes 32 32 4800 piece04800 piece04832)))

end BinaryDeletion.BD05
