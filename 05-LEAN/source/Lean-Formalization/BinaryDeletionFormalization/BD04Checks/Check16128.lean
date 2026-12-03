module

public import BinaryDeletionFormalization.BD04Weights

public section
namespace BinaryDeletion.BD04

set_option maxRecDepth 24000
set_option maxHeartbeats 0

private theorem slice16128 : BD01.scan qualifies 32 16128 = true := by decide +kernel
private theorem slice16160 : BD01.scan qualifies 32 16160 = true := by decide +kernel
private theorem slice16192 : BD01.scan qualifies 32 16192 = true := by decide +kernel
private theorem slice16224 : BD01.scan qualifies 32 16224 = true := by decide +kernel
private theorem slice16256 : BD01.scan qualifies 32 16256 = true := by decide +kernel
private theorem slice16288 : BD01.scan qualifies 32 16288 = true := by decide +kernel
private theorem slice16320 : BD01.scan qualifies 32 16320 = true := by decide +kernel
private theorem slice16352 : BD01.scan qualifies 32 16352 = true := by decide +kernel

theorem check16128 : BD01.scan qualifies 256 16128 = true :=
  (@BD01.combine qualifies 128 128 16128 (@BD01.combine qualifies 64 64 16128 (@BD01.combine qualifies 32 32 16128 slice16128 slice16160) (@BD01.combine qualifies 32 32 16192 slice16192 slice16224)) (@BD01.combine qualifies 64 64 16256 (@BD01.combine qualifies 32 32 16256 slice16256 slice16288) (@BD01.combine qualifies 32 32 16320 slice16320 slice16352)))

end BinaryDeletion.BD04
