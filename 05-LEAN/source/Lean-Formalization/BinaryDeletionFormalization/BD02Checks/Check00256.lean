module

public import BinaryDeletionFormalization.BD02Weights

public section
namespace BinaryDeletion.BD02

set_option maxRecDepth 24000
set_option maxHeartbeats 0

private theorem slice00256 : BD01.scan qualifies 32 256 = true := by decide +kernel
private theorem slice00288 : BD01.scan qualifies 32 288 = true := by decide +kernel
private theorem slice00320 : BD01.scan qualifies 32 320 = true := by decide +kernel
private theorem slice00352 : BD01.scan qualifies 32 352 = true := by decide +kernel
private theorem slice00384 : BD01.scan qualifies 32 384 = true := by decide +kernel
private theorem slice00416 : BD01.scan qualifies 32 416 = true := by decide +kernel
private theorem slice00448 : BD01.scan qualifies 32 448 = true := by decide +kernel
private theorem slice00480 : BD01.scan qualifies 32 480 = true := by decide +kernel

theorem check00256 : BD01.scan qualifies 256 256 = true :=
  (@BD01.combine qualifies 128 128 256 (@BD01.combine qualifies 64 64 256 (@BD01.combine qualifies 32 32 256 slice00256 slice00288) (@BD01.combine qualifies 32 32 320 slice00320 slice00352)) (@BD01.combine qualifies 64 64 384 (@BD01.combine qualifies 32 32 384 slice00384 slice00416) (@BD01.combine qualifies 32 32 448 slice00448 slice00480)))

end BinaryDeletion.BD02
