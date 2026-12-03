module

public import BinaryDeletionFormalization.BD04Weights

public section
namespace BinaryDeletion.BD04

set_option maxRecDepth 24000
set_option maxHeartbeats 0

private theorem slice15104 : BD01.scan qualifies 32 15104 = true := by decide +kernel
private theorem slice15136 : BD01.scan qualifies 32 15136 = true := by decide +kernel
private theorem slice15168 : BD01.scan qualifies 32 15168 = true := by decide +kernel
private theorem slice15200 : BD01.scan qualifies 32 15200 = true := by decide +kernel
private theorem slice15232 : BD01.scan qualifies 32 15232 = true := by decide +kernel
private theorem slice15264 : BD01.scan qualifies 32 15264 = true := by decide +kernel
private theorem slice15296 : BD01.scan qualifies 32 15296 = true := by decide +kernel
private theorem slice15328 : BD01.scan qualifies 32 15328 = true := by decide +kernel

theorem check15104 : BD01.scan qualifies 256 15104 = true :=
  (@BD01.combine qualifies 128 128 15104 (@BD01.combine qualifies 64 64 15104 (@BD01.combine qualifies 32 32 15104 slice15104 slice15136) (@BD01.combine qualifies 32 32 15168 slice15168 slice15200)) (@BD01.combine qualifies 64 64 15232 (@BD01.combine qualifies 32 32 15232 slice15232 slice15264) (@BD01.combine qualifies 32 32 15296 slice15296 slice15328)))

end BinaryDeletion.BD04
