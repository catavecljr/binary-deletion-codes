module

public import BinaryDeletionFormalization.BD02Weights

public section
namespace BinaryDeletion.BD02

set_option maxRecDepth 24000
set_option maxHeartbeats 0

private theorem slice03328 : BD01.scan qualifies 32 3328 = true := by decide +kernel
private theorem slice03360 : BD01.scan qualifies 32 3360 = true := by decide +kernel
private theorem slice03392 : BD01.scan qualifies 32 3392 = true := by decide +kernel
private theorem slice03424 : BD01.scan qualifies 32 3424 = true := by decide +kernel
private theorem slice03456 : BD01.scan qualifies 32 3456 = true := by decide +kernel
private theorem slice03488 : BD01.scan qualifies 32 3488 = true := by decide +kernel
private theorem slice03520 : BD01.scan qualifies 32 3520 = true := by decide +kernel
private theorem slice03552 : BD01.scan qualifies 32 3552 = true := by decide +kernel

theorem check03328 : BD01.scan qualifies 256 3328 = true :=
  (@BD01.combine qualifies 128 128 3328 (@BD01.combine qualifies 64 64 3328 (@BD01.combine qualifies 32 32 3328 slice03328 slice03360) (@BD01.combine qualifies 32 32 3392 slice03392 slice03424)) (@BD01.combine qualifies 64 64 3456 (@BD01.combine qualifies 32 32 3456 slice03456 slice03488) (@BD01.combine qualifies 32 32 3520 slice03520 slice03552)))

end BinaryDeletion.BD02
