module

public import BinaryDeletionFormalization.BD04Weights

public section
namespace BinaryDeletion.BD04

set_option maxRecDepth 24000
set_option maxHeartbeats 0

private theorem slice05120 : BD01.scan qualifies 32 5120 = true := by decide +kernel
private theorem slice05152 : BD01.scan qualifies 32 5152 = true := by decide +kernel
private theorem slice05184 : BD01.scan qualifies 32 5184 = true := by decide +kernel
private theorem slice05216 : BD01.scan qualifies 32 5216 = true := by decide +kernel
private theorem slice05248 : BD01.scan qualifies 32 5248 = true := by decide +kernel
private theorem slice05280 : BD01.scan qualifies 32 5280 = true := by decide +kernel
private theorem slice05312 : BD01.scan qualifies 32 5312 = true := by decide +kernel
private theorem slice05344 : BD01.scan qualifies 32 5344 = true := by decide +kernel

theorem check05120 : BD01.scan qualifies 256 5120 = true :=
  (@BD01.combine qualifies 128 128 5120 (@BD01.combine qualifies 64 64 5120 (@BD01.combine qualifies 32 32 5120 slice05120 slice05152) (@BD01.combine qualifies 32 32 5184 slice05184 slice05216)) (@BD01.combine qualifies 64 64 5248 (@BD01.combine qualifies 32 32 5248 slice05248 slice05280) (@BD01.combine qualifies 32 32 5312 slice05312 slice05344)))

end BinaryDeletion.BD04
