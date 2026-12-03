module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece31744 : BD01.scan routes 32 31744 = true := by decide +kernel
private theorem piece31776 : BD01.scan routes 32 31776 = true := by decide +kernel
private theorem piece31808 : BD01.scan routes 32 31808 = true := by decide +kernel
private theorem piece31840 : BD01.scan routes 32 31840 = true := by decide +kernel
private theorem piece31872 : BD01.scan routes 32 31872 = true := by decide +kernel
private theorem piece31904 : BD01.scan routes 32 31904 = true := by decide +kernel
private theorem piece31936 : BD01.scan routes 32 31936 = true := by decide +kernel
private theorem piece31968 : BD01.scan routes 32 31968 = true := by decide +kernel

theorem checkRoutes31744 : BD01.scan routes 256 31744 = true :=
  (@BD01.combine routes 128 128 31744 (@BD01.combine routes 64 64 31744 (@BD01.combine routes 32 32 31744 piece31744 piece31776) (@BD01.combine routes 32 32 31808 piece31808 piece31840)) (@BD01.combine routes 64 64 31872 (@BD01.combine routes 32 32 31872 piece31872 piece31904) (@BD01.combine routes 32 32 31936 piece31936 piece31968)))

end BinaryDeletion.BD05
