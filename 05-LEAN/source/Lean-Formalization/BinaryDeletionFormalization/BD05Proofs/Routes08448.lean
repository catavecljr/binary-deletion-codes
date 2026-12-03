module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece08448 : BD01.scan routes 32 8448 = true := by decide +kernel
private theorem piece08480 : BD01.scan routes 32 8480 = true := by decide +kernel
private theorem piece08512 : BD01.scan routes 32 8512 = true := by decide +kernel
private theorem piece08544 : BD01.scan routes 32 8544 = true := by decide +kernel
private theorem piece08576 : BD01.scan routes 32 8576 = true := by decide +kernel
private theorem piece08608 : BD01.scan routes 32 8608 = true := by decide +kernel
private theorem piece08640 : BD01.scan routes 32 8640 = true := by decide +kernel
private theorem piece08672 : BD01.scan routes 32 8672 = true := by decide +kernel

theorem checkRoutes08448 : BD01.scan routes 256 8448 = true :=
  (@BD01.combine routes 128 128 8448 (@BD01.combine routes 64 64 8448 (@BD01.combine routes 32 32 8448 piece08448 piece08480) (@BD01.combine routes 32 32 8512 piece08512 piece08544)) (@BD01.combine routes 64 64 8576 (@BD01.combine routes 32 32 8576 piece08576 piece08608) (@BD01.combine routes 32 32 8640 piece08640 piece08672)))

end BinaryDeletion.BD05
