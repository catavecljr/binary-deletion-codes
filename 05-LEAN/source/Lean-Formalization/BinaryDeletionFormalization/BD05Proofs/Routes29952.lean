module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece29952 : BD01.scan routes 32 29952 = true := by decide +kernel
private theorem piece29984 : BD01.scan routes 32 29984 = true := by decide +kernel
private theorem piece30016 : BD01.scan routes 32 30016 = true := by decide +kernel
private theorem piece30048 : BD01.scan routes 32 30048 = true := by decide +kernel
private theorem piece30080 : BD01.scan routes 32 30080 = true := by decide +kernel
private theorem piece30112 : BD01.scan routes 32 30112 = true := by decide +kernel
private theorem piece30144 : BD01.scan routes 32 30144 = true := by decide +kernel
private theorem piece30176 : BD01.scan routes 32 30176 = true := by decide +kernel

theorem checkRoutes29952 : BD01.scan routes 256 29952 = true :=
  (@BD01.combine routes 128 128 29952 (@BD01.combine routes 64 64 29952 (@BD01.combine routes 32 32 29952 piece29952 piece29984) (@BD01.combine routes 32 32 30016 piece30016 piece30048)) (@BD01.combine routes 64 64 30080 (@BD01.combine routes 32 32 30080 piece30080 piece30112) (@BD01.combine routes 32 32 30144 piece30144 piece30176)))

end BinaryDeletion.BD05
