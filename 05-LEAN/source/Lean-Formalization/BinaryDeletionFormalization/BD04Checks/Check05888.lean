module

public import BinaryDeletionFormalization.BD04Weights

public section
namespace BinaryDeletion.BD04

set_option maxRecDepth 24000
set_option maxHeartbeats 0

private theorem slice05888 : BD01.scan qualifies 32 5888 = true := by decide +kernel
private theorem slice05920 : BD01.scan qualifies 32 5920 = true := by decide +kernel
private theorem slice05952 : BD01.scan qualifies 32 5952 = true := by decide +kernel
private theorem slice05984 : BD01.scan qualifies 32 5984 = true := by decide +kernel
private theorem slice06016 : BD01.scan qualifies 32 6016 = true := by decide +kernel
private theorem slice06048 : BD01.scan qualifies 32 6048 = true := by decide +kernel
private theorem slice06080 : BD01.scan qualifies 32 6080 = true := by decide +kernel
private theorem slice06112 : BD01.scan qualifies 32 6112 = true := by decide +kernel

theorem check05888 : BD01.scan qualifies 256 5888 = true :=
  (@BD01.combine qualifies 128 128 5888 (@BD01.combine qualifies 64 64 5888 (@BD01.combine qualifies 32 32 5888 slice05888 slice05920) (@BD01.combine qualifies 32 32 5952 slice05952 slice05984)) (@BD01.combine qualifies 64 64 6016 (@BD01.combine qualifies 32 32 6016 slice06016 slice06048) (@BD01.combine qualifies 32 32 6080 slice06080 slice06112)))

end BinaryDeletion.BD04
