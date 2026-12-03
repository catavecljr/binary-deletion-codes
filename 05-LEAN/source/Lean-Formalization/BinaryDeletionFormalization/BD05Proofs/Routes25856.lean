module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece25856 : BD01.scan routes 32 25856 = true := by decide +kernel
private theorem piece25888 : BD01.scan routes 32 25888 = true := by decide +kernel
private theorem piece25920 : BD01.scan routes 32 25920 = true := by decide +kernel
private theorem piece25952 : BD01.scan routes 32 25952 = true := by decide +kernel
private theorem piece25984 : BD01.scan routes 32 25984 = true := by decide +kernel
private theorem piece26016 : BD01.scan routes 32 26016 = true := by decide +kernel
private theorem piece26048 : BD01.scan routes 32 26048 = true := by decide +kernel
private theorem piece26080 : BD01.scan routes 32 26080 = true := by decide +kernel

theorem checkRoutes25856 : BD01.scan routes 256 25856 = true :=
  (@BD01.combine routes 128 128 25856 (@BD01.combine routes 64 64 25856 (@BD01.combine routes 32 32 25856 piece25856 piece25888) (@BD01.combine routes 32 32 25920 piece25920 piece25952)) (@BD01.combine routes 64 64 25984 (@BD01.combine routes 32 32 25984 piece25984 piece26016) (@BD01.combine routes 32 32 26048 piece26048 piece26080)))

end BinaryDeletion.BD05
