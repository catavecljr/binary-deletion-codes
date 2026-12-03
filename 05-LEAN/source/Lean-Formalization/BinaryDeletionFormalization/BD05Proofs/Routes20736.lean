module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece20736 : BD01.scan routes 32 20736 = true := by decide +kernel
private theorem piece20768 : BD01.scan routes 32 20768 = true := by decide +kernel
private theorem piece20800 : BD01.scan routes 32 20800 = true := by decide +kernel
private theorem piece20832 : BD01.scan routes 32 20832 = true := by decide +kernel
private theorem piece20864 : BD01.scan routes 32 20864 = true := by decide +kernel
private theorem piece20896 : BD01.scan routes 32 20896 = true := by decide +kernel
private theorem piece20928 : BD01.scan routes 32 20928 = true := by decide +kernel
private theorem piece20960 : BD01.scan routes 32 20960 = true := by decide +kernel

theorem checkRoutes20736 : BD01.scan routes 256 20736 = true :=
  (@BD01.combine routes 128 128 20736 (@BD01.combine routes 64 64 20736 (@BD01.combine routes 32 32 20736 piece20736 piece20768) (@BD01.combine routes 32 32 20800 piece20800 piece20832)) (@BD01.combine routes 64 64 20864 (@BD01.combine routes 32 32 20864 piece20864 piece20896) (@BD01.combine routes 32 32 20928 piece20928 piece20960)))

end BinaryDeletion.BD05
