module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece23040 : BD01.scan routes 32 23040 = true := by decide +kernel
private theorem piece23072 : BD01.scan routes 32 23072 = true := by decide +kernel
private theorem piece23104 : BD01.scan routes 32 23104 = true := by decide +kernel
private theorem piece23136 : BD01.scan routes 32 23136 = true := by decide +kernel
private theorem piece23168 : BD01.scan routes 32 23168 = true := by decide +kernel
private theorem piece23200 : BD01.scan routes 32 23200 = true := by decide +kernel
private theorem piece23232 : BD01.scan routes 32 23232 = true := by decide +kernel
private theorem piece23264 : BD01.scan routes 32 23264 = true := by decide +kernel

theorem checkRoutes23040 : BD01.scan routes 256 23040 = true :=
  (@BD01.combine routes 128 128 23040 (@BD01.combine routes 64 64 23040 (@BD01.combine routes 32 32 23040 piece23040 piece23072) (@BD01.combine routes 32 32 23104 piece23104 piece23136)) (@BD01.combine routes 64 64 23168 (@BD01.combine routes 32 32 23168 piece23168 piece23200) (@BD01.combine routes 32 32 23232 piece23232 piece23264)))

end BinaryDeletion.BD05
