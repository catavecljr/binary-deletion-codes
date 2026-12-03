module

public import BinaryDeletionFormalization.BD02Weights

public section
namespace BinaryDeletion.BD02

set_option maxRecDepth 24000
set_option maxHeartbeats 0

private theorem slice03072 : BD01.scan qualifies 32 3072 = true := by decide +kernel
private theorem slice03104 : BD01.scan qualifies 32 3104 = true := by decide +kernel
private theorem slice03136 : BD01.scan qualifies 32 3136 = true := by decide +kernel
private theorem slice03168 : BD01.scan qualifies 32 3168 = true := by decide +kernel
private theorem slice03200 : BD01.scan qualifies 32 3200 = true := by decide +kernel
private theorem slice03232 : BD01.scan qualifies 32 3232 = true := by decide +kernel
private theorem slice03264 : BD01.scan qualifies 32 3264 = true := by decide +kernel
private theorem slice03296 : BD01.scan qualifies 32 3296 = true := by decide +kernel

theorem check03072 : BD01.scan qualifies 256 3072 = true :=
  (@BD01.combine qualifies 128 128 3072 (@BD01.combine qualifies 64 64 3072 (@BD01.combine qualifies 32 32 3072 slice03072 slice03104) (@BD01.combine qualifies 32 32 3136 slice03136 slice03168)) (@BD01.combine qualifies 64 64 3200 (@BD01.combine qualifies 32 32 3200 slice03200 slice03232) (@BD01.combine qualifies 32 32 3264 slice03264 slice03296)))

end BinaryDeletion.BD02
