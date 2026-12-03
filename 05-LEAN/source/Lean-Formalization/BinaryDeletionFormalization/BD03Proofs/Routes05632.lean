module

public import BinaryDeletionFormalization.BD03Data

public section
namespace BinaryDeletion.BD03

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece05632 : BD01.scan routes 32 5632 = true := by decide +kernel
private theorem piece05664 : BD01.scan routes 32 5664 = true := by decide +kernel
private theorem piece05696 : BD01.scan routes 32 5696 = true := by decide +kernel
private theorem piece05728 : BD01.scan routes 32 5728 = true := by decide +kernel
private theorem piece05760 : BD01.scan routes 32 5760 = true := by decide +kernel
private theorem piece05792 : BD01.scan routes 32 5792 = true := by decide +kernel
private theorem piece05824 : BD01.scan routes 32 5824 = true := by decide +kernel
private theorem piece05856 : BD01.scan routes 32 5856 = true := by decide +kernel

theorem checkRoutes05632 : BD01.scan routes 256 5632 = true :=
  (@BD01.combine routes 128 128 5632 (@BD01.combine routes 64 64 5632 (@BD01.combine routes 32 32 5632 piece05632 piece05664) (@BD01.combine routes 32 32 5696 piece05696 piece05728)) (@BD01.combine routes 64 64 5760 (@BD01.combine routes 32 32 5760 piece05760 piece05792) (@BD01.combine routes 32 32 5824 piece05824 piece05856)))

end BinaryDeletion.BD03
