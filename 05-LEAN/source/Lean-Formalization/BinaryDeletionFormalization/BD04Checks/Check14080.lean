module

public import BinaryDeletionFormalization.BD04Weights

public section
namespace BinaryDeletion.BD04

set_option maxRecDepth 24000
set_option maxHeartbeats 0

private theorem slice14080 : BD01.scan qualifies 32 14080 = true := by decide +kernel
private theorem slice14112 : BD01.scan qualifies 32 14112 = true := by decide +kernel
private theorem slice14144 : BD01.scan qualifies 32 14144 = true := by decide +kernel
private theorem slice14176 : BD01.scan qualifies 32 14176 = true := by decide +kernel
private theorem slice14208 : BD01.scan qualifies 32 14208 = true := by decide +kernel
private theorem slice14240 : BD01.scan qualifies 32 14240 = true := by decide +kernel
private theorem slice14272 : BD01.scan qualifies 32 14272 = true := by decide +kernel
private theorem slice14304 : BD01.scan qualifies 32 14304 = true := by decide +kernel

theorem check14080 : BD01.scan qualifies 256 14080 = true :=
  (@BD01.combine qualifies 128 128 14080 (@BD01.combine qualifies 64 64 14080 (@BD01.combine qualifies 32 32 14080 slice14080 slice14112) (@BD01.combine qualifies 32 32 14144 slice14144 slice14176)) (@BD01.combine qualifies 64 64 14208 (@BD01.combine qualifies 32 32 14208 slice14208 slice14240) (@BD01.combine qualifies 32 32 14272 slice14272 slice14304)))

end BinaryDeletion.BD04
