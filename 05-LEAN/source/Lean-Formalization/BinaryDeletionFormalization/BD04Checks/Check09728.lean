module

public import BinaryDeletionFormalization.BD04Weights

public section
namespace BinaryDeletion.BD04

set_option maxRecDepth 24000
set_option maxHeartbeats 0

private theorem slice09728 : BD01.scan qualifies 32 9728 = true := by decide +kernel
private theorem slice09760 : BD01.scan qualifies 32 9760 = true := by decide +kernel
private theorem slice09792 : BD01.scan qualifies 32 9792 = true := by decide +kernel
private theorem slice09824 : BD01.scan qualifies 32 9824 = true := by decide +kernel
private theorem slice09856 : BD01.scan qualifies 32 9856 = true := by decide +kernel
private theorem slice09888 : BD01.scan qualifies 32 9888 = true := by decide +kernel
private theorem slice09920 : BD01.scan qualifies 32 9920 = true := by decide +kernel
private theorem slice09952 : BD01.scan qualifies 32 9952 = true := by decide +kernel

theorem check09728 : BD01.scan qualifies 256 9728 = true :=
  (@BD01.combine qualifies 128 128 9728 (@BD01.combine qualifies 64 64 9728 (@BD01.combine qualifies 32 32 9728 slice09728 slice09760) (@BD01.combine qualifies 32 32 9792 slice09792 slice09824)) (@BD01.combine qualifies 64 64 9856 (@BD01.combine qualifies 32 32 9856 slice09856 slice09888) (@BD01.combine qualifies 32 32 9920 slice09920 slice09952)))

end BinaryDeletion.BD04
