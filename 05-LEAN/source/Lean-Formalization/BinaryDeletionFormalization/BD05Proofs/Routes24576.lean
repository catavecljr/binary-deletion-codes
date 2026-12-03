module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece24576 : BD01.scan routes 32 24576 = true := by decide +kernel
private theorem piece24608 : BD01.scan routes 32 24608 = true := by decide +kernel
private theorem piece24640 : BD01.scan routes 32 24640 = true := by decide +kernel
private theorem piece24672 : BD01.scan routes 32 24672 = true := by decide +kernel
private theorem piece24704 : BD01.scan routes 32 24704 = true := by decide +kernel
private theorem piece24736 : BD01.scan routes 32 24736 = true := by decide +kernel
private theorem piece24768 : BD01.scan routes 32 24768 = true := by decide +kernel
private theorem piece24800 : BD01.scan routes 32 24800 = true := by decide +kernel

theorem checkRoutes24576 : BD01.scan routes 256 24576 = true :=
  (@BD01.combine routes 128 128 24576 (@BD01.combine routes 64 64 24576 (@BD01.combine routes 32 32 24576 piece24576 piece24608) (@BD01.combine routes 32 32 24640 piece24640 piece24672)) (@BD01.combine routes 64 64 24704 (@BD01.combine routes 32 32 24704 piece24704 piece24736) (@BD01.combine routes 32 32 24768 piece24768 piece24800)))

end BinaryDeletion.BD05
