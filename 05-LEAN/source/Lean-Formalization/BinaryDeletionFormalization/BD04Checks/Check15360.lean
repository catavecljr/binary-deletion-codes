module

public import BinaryDeletionFormalization.BD04Weights

public section
namespace BinaryDeletion.BD04

set_option maxRecDepth 24000
set_option maxHeartbeats 0

private theorem slice15360 : BD01.scan qualifies 32 15360 = true := by decide +kernel
private theorem slice15392 : BD01.scan qualifies 32 15392 = true := by decide +kernel
private theorem slice15424 : BD01.scan qualifies 32 15424 = true := by decide +kernel
private theorem slice15456 : BD01.scan qualifies 32 15456 = true := by decide +kernel
private theorem slice15488 : BD01.scan qualifies 32 15488 = true := by decide +kernel
private theorem slice15520 : BD01.scan qualifies 32 15520 = true := by decide +kernel
private theorem slice15552 : BD01.scan qualifies 32 15552 = true := by decide +kernel
private theorem slice15584 : BD01.scan qualifies 32 15584 = true := by decide +kernel

theorem check15360 : BD01.scan qualifies 256 15360 = true :=
  (@BD01.combine qualifies 128 128 15360 (@BD01.combine qualifies 64 64 15360 (@BD01.combine qualifies 32 32 15360 slice15360 slice15392) (@BD01.combine qualifies 32 32 15424 slice15424 slice15456)) (@BD01.combine qualifies 64 64 15488 (@BD01.combine qualifies 32 32 15488 slice15488 slice15520) (@BD01.combine qualifies 32 32 15552 slice15552 slice15584)))

end BinaryDeletion.BD04
