module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece06912 : BD01.scan routes 32 6912 = true := by decide +kernel
private theorem piece06944 : BD01.scan routes 32 6944 = true := by decide +kernel
private theorem piece06976 : BD01.scan routes 32 6976 = true := by decide +kernel
private theorem piece07008 : BD01.scan routes 32 7008 = true := by decide +kernel
private theorem piece07040 : BD01.scan routes 32 7040 = true := by decide +kernel
private theorem piece07072 : BD01.scan routes 32 7072 = true := by decide +kernel
private theorem piece07104 : BD01.scan routes 32 7104 = true := by decide +kernel
private theorem piece07136 : BD01.scan routes 32 7136 = true := by decide +kernel

theorem checkRoutes06912 : BD01.scan routes 256 6912 = true :=
  (@BD01.combine routes 128 128 6912 (@BD01.combine routes 64 64 6912 (@BD01.combine routes 32 32 6912 piece06912 piece06944) (@BD01.combine routes 32 32 6976 piece06976 piece07008)) (@BD01.combine routes 64 64 7040 (@BD01.combine routes 32 32 7040 piece07040 piece07072) (@BD01.combine routes 32 32 7104 piece07104 piece07136)))

end BinaryDeletion.BD05
