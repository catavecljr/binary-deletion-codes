module

public import BinaryDeletionFormalization.BD04Weights

public section
namespace BinaryDeletion.BD04

set_option maxRecDepth 24000
set_option maxHeartbeats 0

private theorem slice14592 : BD01.scan qualifies 32 14592 = true := by decide +kernel
private theorem slice14624 : BD01.scan qualifies 32 14624 = true := by decide +kernel
private theorem slice14656 : BD01.scan qualifies 32 14656 = true := by decide +kernel
private theorem slice14688 : BD01.scan qualifies 32 14688 = true := by decide +kernel
private theorem slice14720 : BD01.scan qualifies 32 14720 = true := by decide +kernel
private theorem slice14752 : BD01.scan qualifies 32 14752 = true := by decide +kernel
private theorem slice14784 : BD01.scan qualifies 32 14784 = true := by decide +kernel
private theorem slice14816 : BD01.scan qualifies 32 14816 = true := by decide +kernel

theorem check14592 : BD01.scan qualifies 256 14592 = true :=
  (@BD01.combine qualifies 128 128 14592 (@BD01.combine qualifies 64 64 14592 (@BD01.combine qualifies 32 32 14592 slice14592 slice14624) (@BD01.combine qualifies 32 32 14656 slice14656 slice14688)) (@BD01.combine qualifies 64 64 14720 (@BD01.combine qualifies 32 32 14720 slice14720 slice14752) (@BD01.combine qualifies 32 32 14784 slice14784 slice14816)))

end BinaryDeletion.BD04
