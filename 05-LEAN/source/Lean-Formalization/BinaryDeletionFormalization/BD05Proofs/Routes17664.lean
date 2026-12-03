module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece17664 : BD01.scan routes 32 17664 = true := by decide +kernel
private theorem piece17696 : BD01.scan routes 32 17696 = true := by decide +kernel
private theorem piece17728 : BD01.scan routes 32 17728 = true := by decide +kernel
private theorem piece17760 : BD01.scan routes 32 17760 = true := by decide +kernel
private theorem piece17792 : BD01.scan routes 32 17792 = true := by decide +kernel
private theorem piece17824 : BD01.scan routes 32 17824 = true := by decide +kernel
private theorem piece17856 : BD01.scan routes 32 17856 = true := by decide +kernel
private theorem piece17888 : BD01.scan routes 32 17888 = true := by decide +kernel

theorem checkRoutes17664 : BD01.scan routes 256 17664 = true :=
  (@BD01.combine routes 128 128 17664 (@BD01.combine routes 64 64 17664 (@BD01.combine routes 32 32 17664 piece17664 piece17696) (@BD01.combine routes 32 32 17728 piece17728 piece17760)) (@BD01.combine routes 64 64 17792 (@BD01.combine routes 32 32 17792 piece17792 piece17824) (@BD01.combine routes 32 32 17856 piece17856 piece17888)))

end BinaryDeletion.BD05
