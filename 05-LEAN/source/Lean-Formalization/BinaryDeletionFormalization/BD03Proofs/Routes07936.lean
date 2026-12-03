module

public import BinaryDeletionFormalization.BD03Data

public section
namespace BinaryDeletion.BD03

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece07936 : BD01.scan routes 32 7936 = true := by decide +kernel
private theorem piece07968 : BD01.scan routes 32 7968 = true := by decide +kernel
private theorem piece08000 : BD01.scan routes 32 8000 = true := by decide +kernel
private theorem piece08032 : BD01.scan routes 32 8032 = true := by decide +kernel
private theorem piece08064 : BD01.scan routes 32 8064 = true := by decide +kernel
private theorem piece08096 : BD01.scan routes 32 8096 = true := by decide +kernel
private theorem piece08128 : BD01.scan routes 32 8128 = true := by decide +kernel
private theorem piece08160 : BD01.scan routes 32 8160 = true := by decide +kernel

theorem checkRoutes07936 : BD01.scan routes 256 7936 = true :=
  (@BD01.combine routes 128 128 7936 (@BD01.combine routes 64 64 7936 (@BD01.combine routes 32 32 7936 piece07936 piece07968) (@BD01.combine routes 32 32 8000 piece08000 piece08032)) (@BD01.combine routes 64 64 8064 (@BD01.combine routes 32 32 8064 piece08064 piece08096) (@BD01.combine routes 32 32 8128 piece08128 piece08160)))

end BinaryDeletion.BD03
