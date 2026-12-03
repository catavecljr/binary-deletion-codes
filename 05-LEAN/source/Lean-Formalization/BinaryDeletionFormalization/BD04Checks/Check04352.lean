module

public import BinaryDeletionFormalization.BD04Weights

public section
namespace BinaryDeletion.BD04

set_option maxRecDepth 24000
set_option maxHeartbeats 0

private theorem slice04352 : BD01.scan qualifies 32 4352 = true := by decide +kernel
private theorem slice04384 : BD01.scan qualifies 32 4384 = true := by decide +kernel
private theorem slice04416 : BD01.scan qualifies 32 4416 = true := by decide +kernel
private theorem slice04448 : BD01.scan qualifies 32 4448 = true := by decide +kernel
private theorem slice04480 : BD01.scan qualifies 32 4480 = true := by decide +kernel
private theorem slice04512 : BD01.scan qualifies 32 4512 = true := by decide +kernel
private theorem slice04544 : BD01.scan qualifies 32 4544 = true := by decide +kernel
private theorem slice04576 : BD01.scan qualifies 32 4576 = true := by decide +kernel

theorem check04352 : BD01.scan qualifies 256 4352 = true :=
  (@BD01.combine qualifies 128 128 4352 (@BD01.combine qualifies 64 64 4352 (@BD01.combine qualifies 32 32 4352 slice04352 slice04384) (@BD01.combine qualifies 32 32 4416 slice04416 slice04448)) (@BD01.combine qualifies 64 64 4480 (@BD01.combine qualifies 32 32 4480 slice04480 slice04512) (@BD01.combine qualifies 32 32 4544 slice04544 slice04576)))

end BinaryDeletion.BD04
