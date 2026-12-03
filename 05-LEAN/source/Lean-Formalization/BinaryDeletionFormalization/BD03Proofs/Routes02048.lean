module

public import BinaryDeletionFormalization.BD03Data

public section
namespace BinaryDeletion.BD03

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece02048 : BD01.scan routes 32 2048 = true := by decide +kernel
private theorem piece02080 : BD01.scan routes 32 2080 = true := by decide +kernel
private theorem piece02112 : BD01.scan routes 32 2112 = true := by decide +kernel
private theorem piece02144 : BD01.scan routes 32 2144 = true := by decide +kernel
private theorem piece02176 : BD01.scan routes 32 2176 = true := by decide +kernel
private theorem piece02208 : BD01.scan routes 32 2208 = true := by decide +kernel
private theorem piece02240 : BD01.scan routes 32 2240 = true := by decide +kernel
private theorem piece02272 : BD01.scan routes 32 2272 = true := by decide +kernel

theorem checkRoutes02048 : BD01.scan routes 256 2048 = true :=
  (@BD01.combine routes 128 128 2048 (@BD01.combine routes 64 64 2048 (@BD01.combine routes 32 32 2048 piece02048 piece02080) (@BD01.combine routes 32 32 2112 piece02112 piece02144)) (@BD01.combine routes 64 64 2176 (@BD01.combine routes 32 32 2176 piece02176 piece02208) (@BD01.combine routes 32 32 2240 piece02240 piece02272)))

end BinaryDeletion.BD03
