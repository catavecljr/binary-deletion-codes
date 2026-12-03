module

public import BinaryDeletionFormalization.BD03Data

public section
namespace BinaryDeletion.BD03

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece02560 : BD01.scan routes 32 2560 = true := by decide +kernel
private theorem piece02592 : BD01.scan routes 32 2592 = true := by decide +kernel
private theorem piece02624 : BD01.scan routes 32 2624 = true := by decide +kernel
private theorem piece02656 : BD01.scan routes 32 2656 = true := by decide +kernel
private theorem piece02688 : BD01.scan routes 32 2688 = true := by decide +kernel
private theorem piece02720 : BD01.scan routes 32 2720 = true := by decide +kernel
private theorem piece02752 : BD01.scan routes 32 2752 = true := by decide +kernel
private theorem piece02784 : BD01.scan routes 32 2784 = true := by decide +kernel

theorem checkRoutes02560 : BD01.scan routes 256 2560 = true :=
  (@BD01.combine routes 128 128 2560 (@BD01.combine routes 64 64 2560 (@BD01.combine routes 32 32 2560 piece02560 piece02592) (@BD01.combine routes 32 32 2624 piece02624 piece02656)) (@BD01.combine routes 64 64 2688 (@BD01.combine routes 32 32 2688 piece02688 piece02720) (@BD01.combine routes 32 32 2752 piece02752 piece02784)))

end BinaryDeletion.BD03
