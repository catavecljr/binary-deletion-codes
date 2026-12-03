module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece19200 : BD01.scan routes 32 19200 = true := by decide +kernel
private theorem piece19232 : BD01.scan routes 32 19232 = true := by decide +kernel
private theorem piece19264 : BD01.scan routes 32 19264 = true := by decide +kernel
private theorem piece19296 : BD01.scan routes 32 19296 = true := by decide +kernel
private theorem piece19328 : BD01.scan routes 32 19328 = true := by decide +kernel
private theorem piece19360 : BD01.scan routes 32 19360 = true := by decide +kernel
private theorem piece19392 : BD01.scan routes 32 19392 = true := by decide +kernel
private theorem piece19424 : BD01.scan routes 32 19424 = true := by decide +kernel

theorem checkRoutes19200 : BD01.scan routes 256 19200 = true :=
  (@BD01.combine routes 128 128 19200 (@BD01.combine routes 64 64 19200 (@BD01.combine routes 32 32 19200 piece19200 piece19232) (@BD01.combine routes 32 32 19264 piece19264 piece19296)) (@BD01.combine routes 64 64 19328 (@BD01.combine routes 32 32 19328 piece19328 piece19360) (@BD01.combine routes 32 32 19392 piece19392 piece19424)))

end BinaryDeletion.BD05
