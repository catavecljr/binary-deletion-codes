module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece09984 : BD01.scan routes 32 9984 = true := by decide +kernel
private theorem piece10016 : BD01.scan routes 32 10016 = true := by decide +kernel
private theorem piece10048 : BD01.scan routes 32 10048 = true := by decide +kernel
private theorem piece10080 : BD01.scan routes 32 10080 = true := by decide +kernel
private theorem piece10112 : BD01.scan routes 32 10112 = true := by decide +kernel
private theorem piece10144 : BD01.scan routes 32 10144 = true := by decide +kernel
private theorem piece10176 : BD01.scan routes 32 10176 = true := by decide +kernel
private theorem piece10208 : BD01.scan routes 32 10208 = true := by decide +kernel

theorem checkRoutes09984 : BD01.scan routes 256 9984 = true :=
  (@BD01.combine routes 128 128 9984 (@BD01.combine routes 64 64 9984 (@BD01.combine routes 32 32 9984 piece09984 piece10016) (@BD01.combine routes 32 32 10048 piece10048 piece10080)) (@BD01.combine routes 64 64 10112 (@BD01.combine routes 32 32 10112 piece10112 piece10144) (@BD01.combine routes 32 32 10176 piece10176 piece10208)))

end BinaryDeletion.BD05
