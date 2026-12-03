module

public import BinaryDeletionFormalization.BD04Weights

public section
namespace BinaryDeletion.BD04

set_option maxRecDepth 24000
set_option maxHeartbeats 0

private theorem slice01280 : BD01.scan qualifies 32 1280 = true := by decide +kernel
private theorem slice01312 : BD01.scan qualifies 32 1312 = true := by decide +kernel
private theorem slice01344 : BD01.scan qualifies 32 1344 = true := by decide +kernel
private theorem slice01376 : BD01.scan qualifies 32 1376 = true := by decide +kernel
private theorem slice01408 : BD01.scan qualifies 32 1408 = true := by decide +kernel
private theorem slice01440 : BD01.scan qualifies 32 1440 = true := by decide +kernel
private theorem slice01472 : BD01.scan qualifies 32 1472 = true := by decide +kernel
private theorem slice01504 : BD01.scan qualifies 32 1504 = true := by decide +kernel

theorem check01280 : BD01.scan qualifies 256 1280 = true :=
  (@BD01.combine qualifies 128 128 1280 (@BD01.combine qualifies 64 64 1280 (@BD01.combine qualifies 32 32 1280 slice01280 slice01312) (@BD01.combine qualifies 32 32 1344 slice01344 slice01376)) (@BD01.combine qualifies 64 64 1408 (@BD01.combine qualifies 32 32 1408 slice01408 slice01440) (@BD01.combine qualifies 32 32 1472 slice01472 slice01504)))

end BinaryDeletion.BD04
