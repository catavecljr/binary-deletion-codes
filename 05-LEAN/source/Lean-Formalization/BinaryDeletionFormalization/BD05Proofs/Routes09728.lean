module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece09728 : BD01.scan routes 32 9728 = true := by decide +kernel
private theorem piece09760 : BD01.scan routes 32 9760 = true := by decide +kernel
private theorem piece09792 : BD01.scan routes 32 9792 = true := by decide +kernel
private theorem piece09824 : BD01.scan routes 32 9824 = true := by decide +kernel
private theorem piece09856 : BD01.scan routes 32 9856 = true := by decide +kernel
private theorem piece09888 : BD01.scan routes 32 9888 = true := by decide +kernel
private theorem piece09920 : BD01.scan routes 32 9920 = true := by decide +kernel
private theorem piece09952 : BD01.scan routes 32 9952 = true := by decide +kernel

theorem checkRoutes09728 : BD01.scan routes 256 9728 = true :=
  (@BD01.combine routes 128 128 9728 (@BD01.combine routes 64 64 9728 (@BD01.combine routes 32 32 9728 piece09728 piece09760) (@BD01.combine routes 32 32 9792 piece09792 piece09824)) (@BD01.combine routes 64 64 9856 (@BD01.combine routes 32 32 9856 piece09856 piece09888) (@BD01.combine routes 32 32 9920 piece09920 piece09952)))

end BinaryDeletion.BD05
