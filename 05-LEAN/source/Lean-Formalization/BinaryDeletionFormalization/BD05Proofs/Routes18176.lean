module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece18176 : BD01.scan routes 32 18176 = true := by decide +kernel
private theorem piece18208 : BD01.scan routes 32 18208 = true := by decide +kernel
private theorem piece18240 : BD01.scan routes 32 18240 = true := by decide +kernel
private theorem piece18272 : BD01.scan routes 32 18272 = true := by decide +kernel
private theorem piece18304 : BD01.scan routes 32 18304 = true := by decide +kernel
private theorem piece18336 : BD01.scan routes 32 18336 = true := by decide +kernel
private theorem piece18368 : BD01.scan routes 32 18368 = true := by decide +kernel
private theorem piece18400 : BD01.scan routes 32 18400 = true := by decide +kernel

theorem checkRoutes18176 : BD01.scan routes 256 18176 = true :=
  (@BD01.combine routes 128 128 18176 (@BD01.combine routes 64 64 18176 (@BD01.combine routes 32 32 18176 piece18176 piece18208) (@BD01.combine routes 32 32 18240 piece18240 piece18272)) (@BD01.combine routes 64 64 18304 (@BD01.combine routes 32 32 18304 piece18304 piece18336) (@BD01.combine routes 32 32 18368 piece18368 piece18400)))

end BinaryDeletion.BD05
