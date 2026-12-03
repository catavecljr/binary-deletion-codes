module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece06656 : BD01.scan routes 32 6656 = true := by decide +kernel
private theorem piece06688 : BD01.scan routes 32 6688 = true := by decide +kernel
private theorem piece06720 : BD01.scan routes 32 6720 = true := by decide +kernel
private theorem piece06752 : BD01.scan routes 32 6752 = true := by decide +kernel
private theorem piece06784 : BD01.scan routes 32 6784 = true := by decide +kernel
private theorem piece06816 : BD01.scan routes 32 6816 = true := by decide +kernel
private theorem piece06848 : BD01.scan routes 32 6848 = true := by decide +kernel
private theorem piece06880 : BD01.scan routes 32 6880 = true := by decide +kernel

theorem checkRoutes06656 : BD01.scan routes 256 6656 = true :=
  (@BD01.combine routes 128 128 6656 (@BD01.combine routes 64 64 6656 (@BD01.combine routes 32 32 6656 piece06656 piece06688) (@BD01.combine routes 32 32 6720 piece06720 piece06752)) (@BD01.combine routes 64 64 6784 (@BD01.combine routes 32 32 6784 piece06784 piece06816) (@BD01.combine routes 32 32 6848 piece06848 piece06880)))

end BinaryDeletion.BD05
