module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece23808 : BD01.scan routes 32 23808 = true := by decide +kernel
private theorem piece23840 : BD01.scan routes 32 23840 = true := by decide +kernel
private theorem piece23872 : BD01.scan routes 32 23872 = true := by decide +kernel
private theorem piece23904 : BD01.scan routes 32 23904 = true := by decide +kernel
private theorem piece23936 : BD01.scan routes 32 23936 = true := by decide +kernel
private theorem piece23968 : BD01.scan routes 32 23968 = true := by decide +kernel
private theorem piece24000 : BD01.scan routes 32 24000 = true := by decide +kernel
private theorem piece24032 : BD01.scan routes 32 24032 = true := by decide +kernel

theorem checkRoutes23808 : BD01.scan routes 256 23808 = true :=
  (@BD01.combine routes 128 128 23808 (@BD01.combine routes 64 64 23808 (@BD01.combine routes 32 32 23808 piece23808 piece23840) (@BD01.combine routes 32 32 23872 piece23872 piece23904)) (@BD01.combine routes 64 64 23936 (@BD01.combine routes 32 32 23936 piece23936 piece23968) (@BD01.combine routes 32 32 24000 piece24000 piece24032)))

end BinaryDeletion.BD05
