module

public import BinaryDeletionFormalization.BD04Weights

public section
namespace BinaryDeletion.BD04

set_option maxRecDepth 24000
set_option maxHeartbeats 0

private theorem slice12288 : BD01.scan qualifies 32 12288 = true := by decide +kernel
private theorem slice12320 : BD01.scan qualifies 32 12320 = true := by decide +kernel
private theorem slice12352 : BD01.scan qualifies 32 12352 = true := by decide +kernel
private theorem slice12384 : BD01.scan qualifies 32 12384 = true := by decide +kernel
private theorem slice12416 : BD01.scan qualifies 32 12416 = true := by decide +kernel
private theorem slice12448 : BD01.scan qualifies 32 12448 = true := by decide +kernel
private theorem slice12480 : BD01.scan qualifies 32 12480 = true := by decide +kernel
private theorem slice12512 : BD01.scan qualifies 32 12512 = true := by decide +kernel

theorem check12288 : BD01.scan qualifies 256 12288 = true :=
  (@BD01.combine qualifies 128 128 12288 (@BD01.combine qualifies 64 64 12288 (@BD01.combine qualifies 32 32 12288 slice12288 slice12320) (@BD01.combine qualifies 32 32 12352 slice12352 slice12384)) (@BD01.combine qualifies 64 64 12416 (@BD01.combine qualifies 32 32 12416 slice12416 slice12448) (@BD01.combine qualifies 32 32 12480 slice12480 slice12512)))

end BinaryDeletion.BD04
