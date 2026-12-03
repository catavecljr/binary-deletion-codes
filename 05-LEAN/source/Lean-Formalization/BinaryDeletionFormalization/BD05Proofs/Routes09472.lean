module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece09472 : BD01.scan routes 32 9472 = true := by decide +kernel
private theorem piece09504 : BD01.scan routes 32 9504 = true := by decide +kernel
private theorem piece09536 : BD01.scan routes 32 9536 = true := by decide +kernel
private theorem piece09568 : BD01.scan routes 32 9568 = true := by decide +kernel
private theorem piece09600 : BD01.scan routes 32 9600 = true := by decide +kernel
private theorem piece09632 : BD01.scan routes 32 9632 = true := by decide +kernel
private theorem piece09664 : BD01.scan routes 32 9664 = true := by decide +kernel
private theorem piece09696 : BD01.scan routes 32 9696 = true := by decide +kernel

theorem checkRoutes09472 : BD01.scan routes 256 9472 = true :=
  (@BD01.combine routes 128 128 9472 (@BD01.combine routes 64 64 9472 (@BD01.combine routes 32 32 9472 piece09472 piece09504) (@BD01.combine routes 32 32 9536 piece09536 piece09568)) (@BD01.combine routes 64 64 9600 (@BD01.combine routes 32 32 9600 piece09600 piece09632) (@BD01.combine routes 32 32 9664 piece09664 piece09696)))

end BinaryDeletion.BD05
