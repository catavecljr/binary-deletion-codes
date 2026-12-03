module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece21760 : BD01.scan routes 32 21760 = true := by decide +kernel
private theorem piece21792 : BD01.scan routes 32 21792 = true := by decide +kernel
private theorem piece21824 : BD01.scan routes 32 21824 = true := by decide +kernel
private theorem piece21856 : BD01.scan routes 32 21856 = true := by decide +kernel
private theorem piece21888 : BD01.scan routes 32 21888 = true := by decide +kernel
private theorem piece21920 : BD01.scan routes 32 21920 = true := by decide +kernel
private theorem piece21952 : BD01.scan routes 32 21952 = true := by decide +kernel
private theorem piece21984 : BD01.scan routes 32 21984 = true := by decide +kernel

theorem checkRoutes21760 : BD01.scan routes 256 21760 = true :=
  (@BD01.combine routes 128 128 21760 (@BD01.combine routes 64 64 21760 (@BD01.combine routes 32 32 21760 piece21760 piece21792) (@BD01.combine routes 32 32 21824 piece21824 piece21856)) (@BD01.combine routes 64 64 21888 (@BD01.combine routes 32 32 21888 piece21888 piece21920) (@BD01.combine routes 32 32 21952 piece21952 piece21984)))

end BinaryDeletion.BD05
