module

public import BinaryDeletionFormalization.BD04Weights

public section
namespace BinaryDeletion.BD04

set_option maxRecDepth 24000
set_option maxHeartbeats 0

private theorem slice12800 : BD01.scan qualifies 32 12800 = true := by decide +kernel
private theorem slice12832 : BD01.scan qualifies 32 12832 = true := by decide +kernel
private theorem slice12864 : BD01.scan qualifies 32 12864 = true := by decide +kernel
private theorem slice12896 : BD01.scan qualifies 32 12896 = true := by decide +kernel
private theorem slice12928 : BD01.scan qualifies 32 12928 = true := by decide +kernel
private theorem slice12960 : BD01.scan qualifies 32 12960 = true := by decide +kernel
private theorem slice12992 : BD01.scan qualifies 32 12992 = true := by decide +kernel
private theorem slice13024 : BD01.scan qualifies 32 13024 = true := by decide +kernel

theorem check12800 : BD01.scan qualifies 256 12800 = true :=
  (@BD01.combine qualifies 128 128 12800 (@BD01.combine qualifies 64 64 12800 (@BD01.combine qualifies 32 32 12800 slice12800 slice12832) (@BD01.combine qualifies 32 32 12864 slice12864 slice12896)) (@BD01.combine qualifies 64 64 12928 (@BD01.combine qualifies 32 32 12928 slice12928 slice12960) (@BD01.combine qualifies 32 32 12992 slice12992 slice13024)))

end BinaryDeletion.BD04
