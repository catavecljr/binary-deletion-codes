module

public import BinaryDeletionFormalization.BD04Weights

public section
namespace BinaryDeletion.BD04

set_option maxRecDepth 24000
set_option maxHeartbeats 0

private theorem slice00000 : BD01.scan qualifies 32 0 = true := by decide +kernel
private theorem slice00032 : BD01.scan qualifies 32 32 = true := by decide +kernel
private theorem slice00064 : BD01.scan qualifies 32 64 = true := by decide +kernel
private theorem slice00096 : BD01.scan qualifies 32 96 = true := by decide +kernel
private theorem slice00128 : BD01.scan qualifies 32 128 = true := by decide +kernel
private theorem slice00160 : BD01.scan qualifies 32 160 = true := by decide +kernel
private theorem slice00192 : BD01.scan qualifies 32 192 = true := by decide +kernel
private theorem slice00224 : BD01.scan qualifies 32 224 = true := by decide +kernel

theorem check00000 : BD01.scan qualifies 256 0 = true :=
  (@BD01.combine qualifies 128 128 0 (@BD01.combine qualifies 64 64 0 (@BD01.combine qualifies 32 32 0 slice00000 slice00032) (@BD01.combine qualifies 32 32 64 slice00064 slice00096)) (@BD01.combine qualifies 64 64 128 (@BD01.combine qualifies 32 32 128 slice00128 slice00160) (@BD01.combine qualifies 32 32 192 slice00192 slice00224)))

end BinaryDeletion.BD04
