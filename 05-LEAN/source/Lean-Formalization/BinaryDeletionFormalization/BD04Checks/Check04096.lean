module

public import BinaryDeletionFormalization.BD04Weights

public section
namespace BinaryDeletion.BD04

set_option maxRecDepth 24000
set_option maxHeartbeats 0

private theorem slice04096 : BD01.scan qualifies 32 4096 = true := by decide +kernel
private theorem slice04128 : BD01.scan qualifies 32 4128 = true := by decide +kernel
private theorem slice04160 : BD01.scan qualifies 32 4160 = true := by decide +kernel
private theorem slice04192 : BD01.scan qualifies 32 4192 = true := by decide +kernel
private theorem slice04224 : BD01.scan qualifies 32 4224 = true := by decide +kernel
private theorem slice04256 : BD01.scan qualifies 32 4256 = true := by decide +kernel
private theorem slice04288 : BD01.scan qualifies 32 4288 = true := by decide +kernel
private theorem slice04320 : BD01.scan qualifies 32 4320 = true := by decide +kernel

theorem check04096 : BD01.scan qualifies 256 4096 = true :=
  (@BD01.combine qualifies 128 128 4096 (@BD01.combine qualifies 64 64 4096 (@BD01.combine qualifies 32 32 4096 slice04096 slice04128) (@BD01.combine qualifies 32 32 4160 slice04160 slice04192)) (@BD01.combine qualifies 64 64 4224 (@BD01.combine qualifies 32 32 4224 slice04224 slice04256) (@BD01.combine qualifies 32 32 4288 slice04288 slice04320)))

end BinaryDeletion.BD04
