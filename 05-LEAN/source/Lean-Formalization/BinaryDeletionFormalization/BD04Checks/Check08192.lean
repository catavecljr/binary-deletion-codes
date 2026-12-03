module

public import BinaryDeletionFormalization.BD04Weights

public section
namespace BinaryDeletion.BD04

set_option maxRecDepth 24000
set_option maxHeartbeats 0

private theorem slice08192 : BD01.scan qualifies 32 8192 = true := by decide +kernel
private theorem slice08224 : BD01.scan qualifies 32 8224 = true := by decide +kernel
private theorem slice08256 : BD01.scan qualifies 32 8256 = true := by decide +kernel
private theorem slice08288 : BD01.scan qualifies 32 8288 = true := by decide +kernel
private theorem slice08320 : BD01.scan qualifies 32 8320 = true := by decide +kernel
private theorem slice08352 : BD01.scan qualifies 32 8352 = true := by decide +kernel
private theorem slice08384 : BD01.scan qualifies 32 8384 = true := by decide +kernel
private theorem slice08416 : BD01.scan qualifies 32 8416 = true := by decide +kernel

theorem check08192 : BD01.scan qualifies 256 8192 = true :=
  (@BD01.combine qualifies 128 128 8192 (@BD01.combine qualifies 64 64 8192 (@BD01.combine qualifies 32 32 8192 slice08192 slice08224) (@BD01.combine qualifies 32 32 8256 slice08256 slice08288)) (@BD01.combine qualifies 64 64 8320 (@BD01.combine qualifies 32 32 8320 slice08320 slice08352) (@BD01.combine qualifies 32 32 8384 slice08384 slice08416)))

end BinaryDeletion.BD04
