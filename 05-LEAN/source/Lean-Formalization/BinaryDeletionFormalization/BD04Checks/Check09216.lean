module

public import BinaryDeletionFormalization.BD04Weights

public section
namespace BinaryDeletion.BD04

set_option maxRecDepth 24000
set_option maxHeartbeats 0

private theorem slice09216 : BD01.scan qualifies 32 9216 = true := by decide +kernel
private theorem slice09248 : BD01.scan qualifies 32 9248 = true := by decide +kernel
private theorem slice09280 : BD01.scan qualifies 32 9280 = true := by decide +kernel
private theorem slice09312 : BD01.scan qualifies 32 9312 = true := by decide +kernel
private theorem slice09344 : BD01.scan qualifies 32 9344 = true := by decide +kernel
private theorem slice09376 : BD01.scan qualifies 32 9376 = true := by decide +kernel
private theorem slice09408 : BD01.scan qualifies 32 9408 = true := by decide +kernel
private theorem slice09440 : BD01.scan qualifies 32 9440 = true := by decide +kernel

theorem check09216 : BD01.scan qualifies 256 9216 = true :=
  (@BD01.combine qualifies 128 128 9216 (@BD01.combine qualifies 64 64 9216 (@BD01.combine qualifies 32 32 9216 slice09216 slice09248) (@BD01.combine qualifies 32 32 9280 slice09280 slice09312)) (@BD01.combine qualifies 64 64 9344 (@BD01.combine qualifies 32 32 9344 slice09344 slice09376) (@BD01.combine qualifies 32 32 9408 slice09408 slice09440)))

end BinaryDeletion.BD04
