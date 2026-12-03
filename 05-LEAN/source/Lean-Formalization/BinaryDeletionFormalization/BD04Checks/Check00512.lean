module

public import BinaryDeletionFormalization.BD04Weights

public section
namespace BinaryDeletion.BD04

set_option maxRecDepth 24000
set_option maxHeartbeats 0

private theorem slice00512 : BD01.scan qualifies 32 512 = true := by decide +kernel
private theorem slice00544 : BD01.scan qualifies 32 544 = true := by decide +kernel
private theorem slice00576 : BD01.scan qualifies 32 576 = true := by decide +kernel
private theorem slice00608 : BD01.scan qualifies 32 608 = true := by decide +kernel
private theorem slice00640 : BD01.scan qualifies 32 640 = true := by decide +kernel
private theorem slice00672 : BD01.scan qualifies 32 672 = true := by decide +kernel
private theorem slice00704 : BD01.scan qualifies 32 704 = true := by decide +kernel
private theorem slice00736 : BD01.scan qualifies 32 736 = true := by decide +kernel

theorem check00512 : BD01.scan qualifies 256 512 = true :=
  (@BD01.combine qualifies 128 128 512 (@BD01.combine qualifies 64 64 512 (@BD01.combine qualifies 32 32 512 slice00512 slice00544) (@BD01.combine qualifies 32 32 576 slice00576 slice00608)) (@BD01.combine qualifies 64 64 640 (@BD01.combine qualifies 32 32 640 slice00640 slice00672) (@BD01.combine qualifies 32 32 704 slice00704 slice00736)))

end BinaryDeletion.BD04
