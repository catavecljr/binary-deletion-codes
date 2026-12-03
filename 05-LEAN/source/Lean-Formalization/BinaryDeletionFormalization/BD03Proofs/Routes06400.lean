module

public import BinaryDeletionFormalization.BD03Data

public section
namespace BinaryDeletion.BD03

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece06400 : BD01.scan routes 32 6400 = true := by decide +kernel
private theorem piece06432 : BD01.scan routes 32 6432 = true := by decide +kernel
private theorem piece06464 : BD01.scan routes 32 6464 = true := by decide +kernel
private theorem piece06496 : BD01.scan routes 32 6496 = true := by decide +kernel
private theorem piece06528 : BD01.scan routes 32 6528 = true := by decide +kernel
private theorem piece06560 : BD01.scan routes 32 6560 = true := by decide +kernel
private theorem piece06592 : BD01.scan routes 32 6592 = true := by decide +kernel
private theorem piece06624 : BD01.scan routes 32 6624 = true := by decide +kernel

theorem checkRoutes06400 : BD01.scan routes 256 6400 = true :=
  (@BD01.combine routes 128 128 6400 (@BD01.combine routes 64 64 6400 (@BD01.combine routes 32 32 6400 piece06400 piece06432) (@BD01.combine routes 32 32 6464 piece06464 piece06496)) (@BD01.combine routes 64 64 6528 (@BD01.combine routes 32 32 6528 piece06528 piece06560) (@BD01.combine routes 32 32 6592 piece06592 piece06624)))

end BinaryDeletion.BD03
