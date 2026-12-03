module

public import BinaryDeletionFormalization.BD04Weights

public section
namespace BinaryDeletion.BD04

set_option maxRecDepth 24000
set_option maxHeartbeats 0

private theorem slice05632 : BD01.scan qualifies 32 5632 = true := by decide +kernel
private theorem slice05664 : BD01.scan qualifies 32 5664 = true := by decide +kernel
private theorem slice05696 : BD01.scan qualifies 32 5696 = true := by decide +kernel
private theorem slice05728 : BD01.scan qualifies 32 5728 = true := by decide +kernel
private theorem slice05760 : BD01.scan qualifies 32 5760 = true := by decide +kernel
private theorem slice05792 : BD01.scan qualifies 32 5792 = true := by decide +kernel
private theorem slice05824 : BD01.scan qualifies 32 5824 = true := by decide +kernel
private theorem slice05856 : BD01.scan qualifies 32 5856 = true := by decide +kernel

theorem check05632 : BD01.scan qualifies 256 5632 = true :=
  (@BD01.combine qualifies 128 128 5632 (@BD01.combine qualifies 64 64 5632 (@BD01.combine qualifies 32 32 5632 slice05632 slice05664) (@BD01.combine qualifies 32 32 5696 slice05696 slice05728)) (@BD01.combine qualifies 64 64 5760 (@BD01.combine qualifies 32 32 5760 slice05760 slice05792) (@BD01.combine qualifies 32 32 5824 slice05824 slice05856)))

end BinaryDeletion.BD04
