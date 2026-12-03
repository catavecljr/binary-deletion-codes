module

public import BinaryDeletionFormalization.BD04Weights

public section
namespace BinaryDeletion.BD04

set_option maxRecDepth 24000
set_option maxHeartbeats 0

private theorem slice08704 : BD01.scan qualifies 32 8704 = true := by decide +kernel
private theorem slice08736 : BD01.scan qualifies 32 8736 = true := by decide +kernel
private theorem slice08768 : BD01.scan qualifies 32 8768 = true := by decide +kernel
private theorem slice08800 : BD01.scan qualifies 32 8800 = true := by decide +kernel
private theorem slice08832 : BD01.scan qualifies 32 8832 = true := by decide +kernel
private theorem slice08864 : BD01.scan qualifies 32 8864 = true := by decide +kernel
private theorem slice08896 : BD01.scan qualifies 32 8896 = true := by decide +kernel
private theorem slice08928 : BD01.scan qualifies 32 8928 = true := by decide +kernel

theorem check08704 : BD01.scan qualifies 256 8704 = true :=
  (@BD01.combine qualifies 128 128 8704 (@BD01.combine qualifies 64 64 8704 (@BD01.combine qualifies 32 32 8704 slice08704 slice08736) (@BD01.combine qualifies 32 32 8768 slice08768 slice08800)) (@BD01.combine qualifies 64 64 8832 (@BD01.combine qualifies 32 32 8832 slice08832 slice08864) (@BD01.combine qualifies 32 32 8896 slice08896 slice08928)))

end BinaryDeletion.BD04
