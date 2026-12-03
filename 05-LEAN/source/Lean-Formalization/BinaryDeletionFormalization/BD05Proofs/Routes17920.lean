module

public import BinaryDeletionFormalization.BD05Data

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem piece17920 : BD01.scan routes 32 17920 = true := by decide +kernel
private theorem piece17952 : BD01.scan routes 32 17952 = true := by decide +kernel
private theorem piece17984 : BD01.scan routes 32 17984 = true := by decide +kernel
private theorem piece18016 : BD01.scan routes 32 18016 = true := by decide +kernel
private theorem piece18048 : BD01.scan routes 32 18048 = true := by decide +kernel
private theorem piece18080 : BD01.scan routes 32 18080 = true := by decide +kernel
private theorem piece18112 : BD01.scan routes 32 18112 = true := by decide +kernel
private theorem piece18144 : BD01.scan routes 32 18144 = true := by decide +kernel

theorem checkRoutes17920 : BD01.scan routes 256 17920 = true :=
  (@BD01.combine routes 128 128 17920 (@BD01.combine routes 64 64 17920 (@BD01.combine routes 32 32 17920 piece17920 piece17952) (@BD01.combine routes 32 32 17984 piece17984 piece18016)) (@BD01.combine routes 64 64 18048 (@BD01.combine routes 32 32 18048 piece18048 piece18080) (@BD01.combine routes 32 32 18112 piece18112 piece18144)))

end BinaryDeletion.BD05
