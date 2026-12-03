module

public import BinaryDeletionFormalization.BD04Weights

public section
namespace BinaryDeletion.BD04

set_option maxRecDepth 24000
set_option maxHeartbeats 0

private theorem slice02816 : BD01.scan qualifies 32 2816 = true := by decide +kernel
private theorem slice02848 : BD01.scan qualifies 32 2848 = true := by decide +kernel
private theorem slice02880 : BD01.scan qualifies 32 2880 = true := by decide +kernel
private theorem slice02912 : BD01.scan qualifies 32 2912 = true := by decide +kernel
private theorem slice02944 : BD01.scan qualifies 32 2944 = true := by decide +kernel
private theorem slice02976 : BD01.scan qualifies 32 2976 = true := by decide +kernel
private theorem slice03008 : BD01.scan qualifies 32 3008 = true := by decide +kernel
private theorem slice03040 : BD01.scan qualifies 32 3040 = true := by decide +kernel

theorem check02816 : BD01.scan qualifies 256 2816 = true :=
  (@BD01.combine qualifies 128 128 2816 (@BD01.combine qualifies 64 64 2816 (@BD01.combine qualifies 32 32 2816 slice02816 slice02848) (@BD01.combine qualifies 32 32 2880 slice02880 slice02912)) (@BD01.combine qualifies 64 64 2944 (@BD01.combine qualifies 32 32 2944 slice02944 slice02976) (@BD01.combine qualifies 32 32 3008 slice03008 slice03040)))

end BinaryDeletion.BD04
