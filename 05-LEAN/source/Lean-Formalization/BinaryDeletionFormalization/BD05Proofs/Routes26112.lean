module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece26112 : BD01.scan routes 32 26112 = true := by decide +kernel
private theorem piece26144 : BD01.scan routes 32 26144 = true := by decide +kernel
private theorem piece26176 : BD01.scan routes 32 26176 = true := by decide +kernel
private theorem piece26208 : BD01.scan routes 32 26208 = true := by decide +kernel
private theorem piece26240 : BD01.scan routes 32 26240 = true := by decide +kernel
private theorem piece26272 : BD01.scan routes 32 26272 = true := by decide +kernel
private theorem piece26304 : BD01.scan routes 32 26304 = true := by decide +kernel
private theorem piece26336 : BD01.scan routes 32 26336 = true := by decide +kernel

theorem checkRoutes26112 : BD01.scan routes 256 26112 = true :=
  (@BD01.combine routes 128 128 26112 (@BD01.combine routes 64 64 26112 (@BD01.combine routes 32 32 26112 piece26112 piece26144) (@BD01.combine routes 32 32 26176 piece26176 piece26208)) (@BD01.combine routes 64 64 26240 (@BD01.combine routes 32 32 26240 piece26240 piece26272) (@BD01.combine routes 32 32 26304 piece26304 piece26336)))

end BinaryDeletion.BD05
