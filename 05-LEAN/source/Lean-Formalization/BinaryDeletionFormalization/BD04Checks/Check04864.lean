module

public import BinaryDeletionFormalization.BD04Weights

public section
namespace BinaryDeletion.BD04

set_option maxRecDepth 24000
set_option maxHeartbeats 0

private theorem slice04864 : BD01.scan qualifies 32 4864 = true := by decide +kernel
private theorem slice04896 : BD01.scan qualifies 32 4896 = true := by decide +kernel
private theorem slice04928 : BD01.scan qualifies 32 4928 = true := by decide +kernel
private theorem slice04960 : BD01.scan qualifies 32 4960 = true := by decide +kernel
private theorem slice04992 : BD01.scan qualifies 32 4992 = true := by decide +kernel
private theorem slice05024 : BD01.scan qualifies 32 5024 = true := by decide +kernel
private theorem slice05056 : BD01.scan qualifies 32 5056 = true := by decide +kernel
private theorem slice05088 : BD01.scan qualifies 32 5088 = true := by decide +kernel

theorem check04864 : BD01.scan qualifies 256 4864 = true :=
  (@BD01.combine qualifies 128 128 4864 (@BD01.combine qualifies 64 64 4864 (@BD01.combine qualifies 32 32 4864 slice04864 slice04896) (@BD01.combine qualifies 32 32 4928 slice04928 slice04960)) (@BD01.combine qualifies 64 64 4992 (@BD01.combine qualifies 32 32 4992 slice04992 slice05024) (@BD01.combine qualifies 32 32 5056 slice05056 slice05088)))

end BinaryDeletion.BD04
