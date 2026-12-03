module

public import BinaryDeletionFormalization.BD04Weights

public section
namespace BinaryDeletion.BD04

set_option maxRecDepth 24000
set_option maxHeartbeats 0

private theorem slice11264 : BD01.scan qualifies 32 11264 = true := by decide +kernel
private theorem slice11296 : BD01.scan qualifies 32 11296 = true := by decide +kernel
private theorem slice11328 : BD01.scan qualifies 32 11328 = true := by decide +kernel
private theorem slice11360 : BD01.scan qualifies 32 11360 = true := by decide +kernel
private theorem slice11392 : BD01.scan qualifies 32 11392 = true := by decide +kernel
private theorem slice11424 : BD01.scan qualifies 32 11424 = true := by decide +kernel
private theorem slice11456 : BD01.scan qualifies 32 11456 = true := by decide +kernel
private theorem slice11488 : BD01.scan qualifies 32 11488 = true := by decide +kernel

theorem check11264 : BD01.scan qualifies 256 11264 = true :=
  (@BD01.combine qualifies 128 128 11264 (@BD01.combine qualifies 64 64 11264 (@BD01.combine qualifies 32 32 11264 slice11264 slice11296) (@BD01.combine qualifies 32 32 11328 slice11328 slice11360)) (@BD01.combine qualifies 64 64 11392 (@BD01.combine qualifies 32 32 11392 slice11392 slice11424) (@BD01.combine qualifies 32 32 11456 slice11456 slice11488)))

end BinaryDeletion.BD04
