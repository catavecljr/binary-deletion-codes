module

public import BinaryDeletionFormalization.BD04Weights

public section
namespace BinaryDeletion.BD04

set_option maxRecDepth 24000
set_option maxHeartbeats 0

private theorem slice02048 : BD01.scan qualifies 32 2048 = true := by decide +kernel
private theorem slice02080 : BD01.scan qualifies 32 2080 = true := by decide +kernel
private theorem slice02112 : BD01.scan qualifies 32 2112 = true := by decide +kernel
private theorem slice02144 : BD01.scan qualifies 32 2144 = true := by decide +kernel
private theorem slice02176 : BD01.scan qualifies 32 2176 = true := by decide +kernel
private theorem slice02208 : BD01.scan qualifies 32 2208 = true := by decide +kernel
private theorem slice02240 : BD01.scan qualifies 32 2240 = true := by decide +kernel
private theorem slice02272 : BD01.scan qualifies 32 2272 = true := by decide +kernel

theorem check02048 : BD01.scan qualifies 256 2048 = true :=
  (@BD01.combine qualifies 128 128 2048 (@BD01.combine qualifies 64 64 2048 (@BD01.combine qualifies 32 32 2048 slice02048 slice02080) (@BD01.combine qualifies 32 32 2112 slice02112 slice02144)) (@BD01.combine qualifies 64 64 2176 (@BD01.combine qualifies 32 32 2176 slice02176 slice02208) (@BD01.combine qualifies 32 32 2240 slice02240 slice02272)))

end BinaryDeletion.BD04
