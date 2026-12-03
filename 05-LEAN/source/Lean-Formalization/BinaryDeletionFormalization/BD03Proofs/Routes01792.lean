module

public import BinaryDeletionFormalization.BD03Data

public section
namespace BinaryDeletion.BD03

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece01792 : BD01.scan routes 32 1792 = true := by decide +kernel
private theorem piece01824 : BD01.scan routes 32 1824 = true := by decide +kernel
private theorem piece01856 : BD01.scan routes 32 1856 = true := by decide +kernel
private theorem piece01888 : BD01.scan routes 32 1888 = true := by decide +kernel
private theorem piece01920 : BD01.scan routes 32 1920 = true := by decide +kernel
private theorem piece01952 : BD01.scan routes 32 1952 = true := by decide +kernel
private theorem piece01984 : BD01.scan routes 32 1984 = true := by decide +kernel
private theorem piece02016 : BD01.scan routes 32 2016 = true := by decide +kernel

theorem checkRoutes01792 : BD01.scan routes 256 1792 = true :=
  (@BD01.combine routes 128 128 1792 (@BD01.combine routes 64 64 1792 (@BD01.combine routes 32 32 1792 piece01792 piece01824) (@BD01.combine routes 32 32 1856 piece01856 piece01888)) (@BD01.combine routes 64 64 1920 (@BD01.combine routes 32 32 1920 piece01920 piece01952) (@BD01.combine routes 32 32 1984 piece01984 piece02016)))

end BinaryDeletion.BD03
