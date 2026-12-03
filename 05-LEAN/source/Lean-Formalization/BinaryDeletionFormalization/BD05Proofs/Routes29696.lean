module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece29696 : BD01.scan routes 32 29696 = true := by decide +kernel
private theorem piece29728 : BD01.scan routes 32 29728 = true := by decide +kernel
private theorem piece29760 : BD01.scan routes 32 29760 = true := by decide +kernel
private theorem piece29792 : BD01.scan routes 32 29792 = true := by decide +kernel
private theorem piece29824 : BD01.scan routes 32 29824 = true := by decide +kernel
private theorem piece29856 : BD01.scan routes 32 29856 = true := by decide +kernel
private theorem piece29888 : BD01.scan routes 32 29888 = true := by decide +kernel
private theorem piece29920 : BD01.scan routes 32 29920 = true := by decide +kernel

theorem checkRoutes29696 : BD01.scan routes 256 29696 = true :=
  (@BD01.combine routes 128 128 29696 (@BD01.combine routes 64 64 29696 (@BD01.combine routes 32 32 29696 piece29696 piece29728) (@BD01.combine routes 32 32 29760 piece29760 piece29792)) (@BD01.combine routes 64 64 29824 (@BD01.combine routes 32 32 29824 piece29824 piece29856) (@BD01.combine routes 32 32 29888 piece29888 piece29920)))

end BinaryDeletion.BD05
