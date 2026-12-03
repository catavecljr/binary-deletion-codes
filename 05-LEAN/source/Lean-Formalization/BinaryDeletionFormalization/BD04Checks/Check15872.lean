module

public import BinaryDeletionFormalization.BD04Weights

public section
namespace BinaryDeletion.BD04

set_option maxRecDepth 24000
set_option maxHeartbeats 0

private theorem slice15872 : BD01.scan qualifies 32 15872 = true := by decide +kernel
private theorem slice15904 : BD01.scan qualifies 32 15904 = true := by decide +kernel
private theorem slice15936 : BD01.scan qualifies 32 15936 = true := by decide +kernel
private theorem slice15968 : BD01.scan qualifies 32 15968 = true := by decide +kernel
private theorem slice16000 : BD01.scan qualifies 32 16000 = true := by decide +kernel
private theorem slice16032 : BD01.scan qualifies 32 16032 = true := by decide +kernel
private theorem slice16064 : BD01.scan qualifies 32 16064 = true := by decide +kernel
private theorem slice16096 : BD01.scan qualifies 32 16096 = true := by decide +kernel

theorem check15872 : BD01.scan qualifies 256 15872 = true :=
  (@BD01.combine qualifies 128 128 15872 (@BD01.combine qualifies 64 64 15872 (@BD01.combine qualifies 32 32 15872 slice15872 slice15904) (@BD01.combine qualifies 32 32 15936 slice15936 slice15968)) (@BD01.combine qualifies 64 64 16000 (@BD01.combine qualifies 32 32 16000 slice16000 slice16032) (@BD01.combine qualifies 32 32 16064 slice16064 slice16096)))

end BinaryDeletion.BD04
