module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece08960 : BD01.scan routes 32 8960 = true := by decide +kernel
private theorem piece08992 : BD01.scan routes 32 8992 = true := by decide +kernel
private theorem piece09024 : BD01.scan routes 32 9024 = true := by decide +kernel
private theorem piece09056 : BD01.scan routes 32 9056 = true := by decide +kernel
private theorem piece09088 : BD01.scan routes 32 9088 = true := by decide +kernel
private theorem piece09120 : BD01.scan routes 32 9120 = true := by decide +kernel
private theorem piece09152 : BD01.scan routes 32 9152 = true := by decide +kernel
private theorem piece09184 : BD01.scan routes 32 9184 = true := by decide +kernel

theorem checkRoutes08960 : BD01.scan routes 256 8960 = true :=
  (@BD01.combine routes 128 128 8960 (@BD01.combine routes 64 64 8960 (@BD01.combine routes 32 32 8960 piece08960 piece08992) (@BD01.combine routes 32 32 9024 piece09024 piece09056)) (@BD01.combine routes 64 64 9088 (@BD01.combine routes 32 32 9088 piece09088 piece09120) (@BD01.combine routes 32 32 9152 piece09152 piece09184)))

end BinaryDeletion.BD05
