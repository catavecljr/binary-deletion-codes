module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece19968 : BD01.scan routes 32 19968 = true := by decide +kernel
private theorem piece20000 : BD01.scan routes 32 20000 = true := by decide +kernel
private theorem piece20032 : BD01.scan routes 32 20032 = true := by decide +kernel
private theorem piece20064 : BD01.scan routes 32 20064 = true := by decide +kernel
private theorem piece20096 : BD01.scan routes 32 20096 = true := by decide +kernel
private theorem piece20128 : BD01.scan routes 32 20128 = true := by decide +kernel
private theorem piece20160 : BD01.scan routes 32 20160 = true := by decide +kernel
private theorem piece20192 : BD01.scan routes 32 20192 = true := by decide +kernel

theorem checkRoutes19968 : BD01.scan routes 256 19968 = true :=
  (@BD01.combine routes 128 128 19968 (@BD01.combine routes 64 64 19968 (@BD01.combine routes 32 32 19968 piece19968 piece20000) (@BD01.combine routes 32 32 20032 piece20032 piece20064)) (@BD01.combine routes 64 64 20096 (@BD01.combine routes 32 32 20096 piece20096 piece20128) (@BD01.combine routes 32 32 20160 piece20160 piece20192)))

end BinaryDeletion.BD05
