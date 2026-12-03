module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece30208 : BD01.scan routes 32 30208 = true := by decide +kernel
private theorem piece30240 : BD01.scan routes 32 30240 = true := by decide +kernel
private theorem piece30272 : BD01.scan routes 32 30272 = true := by decide +kernel
private theorem piece30304 : BD01.scan routes 32 30304 = true := by decide +kernel
private theorem piece30336 : BD01.scan routes 32 30336 = true := by decide +kernel
private theorem piece30368 : BD01.scan routes 32 30368 = true := by decide +kernel
private theorem piece30400 : BD01.scan routes 32 30400 = true := by decide +kernel
private theorem piece30432 : BD01.scan routes 32 30432 = true := by decide +kernel

theorem checkRoutes30208 : BD01.scan routes 256 30208 = true :=
  (@BD01.combine routes 128 128 30208 (@BD01.combine routes 64 64 30208 (@BD01.combine routes 32 32 30208 piece30208 piece30240) (@BD01.combine routes 32 32 30272 piece30272 piece30304)) (@BD01.combine routes 64 64 30336 (@BD01.combine routes 32 32 30336 piece30336 piece30368) (@BD01.combine routes 32 32 30400 piece30400 piece30432)))

end BinaryDeletion.BD05
