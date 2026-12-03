module

public import BinaryDeletionFormalization.BD02Weights

public section
namespace BinaryDeletion.BD02

set_option maxRecDepth 24000
set_option maxHeartbeats 0

private theorem slice00768 : BD01.scan qualifies 32 768 = true := by decide +kernel
private theorem slice00800 : BD01.scan qualifies 32 800 = true := by decide +kernel
private theorem slice00832 : BD01.scan qualifies 32 832 = true := by decide +kernel
private theorem slice00864 : BD01.scan qualifies 32 864 = true := by decide +kernel
private theorem slice00896 : BD01.scan qualifies 32 896 = true := by decide +kernel
private theorem slice00928 : BD01.scan qualifies 32 928 = true := by decide +kernel
private theorem slice00960 : BD01.scan qualifies 32 960 = true := by decide +kernel
private theorem slice00992 : BD01.scan qualifies 32 992 = true := by decide +kernel

theorem check00768 : BD01.scan qualifies 256 768 = true :=
  (@BD01.combine qualifies 128 128 768 (@BD01.combine qualifies 64 64 768 (@BD01.combine qualifies 32 32 768 slice00768 slice00800) (@BD01.combine qualifies 32 32 832 slice00832 slice00864)) (@BD01.combine qualifies 64 64 896 (@BD01.combine qualifies 32 32 896 slice00896 slice00928) (@BD01.combine qualifies 32 32 960 slice00960 slice00992)))

end BinaryDeletion.BD02
