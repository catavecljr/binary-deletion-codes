module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece06144 : BD01.scan routes 32 6144 = true := by decide +kernel
private theorem piece06176 : BD01.scan routes 32 6176 = true := by decide +kernel
private theorem piece06208 : BD01.scan routes 32 6208 = true := by decide +kernel
private theorem piece06240 : BD01.scan routes 32 6240 = true := by decide +kernel
private theorem piece06272 : BD01.scan routes 32 6272 = true := by decide +kernel
private theorem piece06304 : BD01.scan routes 32 6304 = true := by decide +kernel
private theorem piece06336 : BD01.scan routes 32 6336 = true := by decide +kernel
private theorem piece06368 : BD01.scan routes 32 6368 = true := by decide +kernel

theorem checkRoutes06144 : BD01.scan routes 256 6144 = true :=
  (@BD01.combine routes 128 128 6144 (@BD01.combine routes 64 64 6144 (@BD01.combine routes 32 32 6144 piece06144 piece06176) (@BD01.combine routes 32 32 6208 piece06208 piece06240)) (@BD01.combine routes 64 64 6272 (@BD01.combine routes 32 32 6272 piece06272 piece06304) (@BD01.combine routes 32 32 6336 piece06336 piece06368)))

end BinaryDeletion.BD05
