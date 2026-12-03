module

public import BinaryDeletionFormalization.BD04Weights

public section
namespace BinaryDeletion.BD04

set_option maxRecDepth 24000
set_option maxHeartbeats 0

private theorem slice14848 : BD01.scan qualifies 32 14848 = true := by decide +kernel
private theorem slice14880 : BD01.scan qualifies 32 14880 = true := by decide +kernel
private theorem slice14912 : BD01.scan qualifies 32 14912 = true := by decide +kernel
private theorem slice14944 : BD01.scan qualifies 32 14944 = true := by decide +kernel
private theorem slice14976 : BD01.scan qualifies 32 14976 = true := by decide +kernel
private theorem slice15008 : BD01.scan qualifies 32 15008 = true := by decide +kernel
private theorem slice15040 : BD01.scan qualifies 32 15040 = true := by decide +kernel
private theorem slice15072 : BD01.scan qualifies 32 15072 = true := by decide +kernel

theorem check14848 : BD01.scan qualifies 256 14848 = true :=
  (@BD01.combine qualifies 128 128 14848 (@BD01.combine qualifies 64 64 14848 (@BD01.combine qualifies 32 32 14848 slice14848 slice14880) (@BD01.combine qualifies 32 32 14912 slice14912 slice14944)) (@BD01.combine qualifies 64 64 14976 (@BD01.combine qualifies 32 32 14976 slice14976 slice15008) (@BD01.combine qualifies 32 32 15040 slice15040 slice15072)))

end BinaryDeletion.BD04
