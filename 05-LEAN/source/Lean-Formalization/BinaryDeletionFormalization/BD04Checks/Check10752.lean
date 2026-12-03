module

public import BinaryDeletionFormalization.BD04Weights

public section
namespace BinaryDeletion.BD04

set_option maxRecDepth 24000
set_option maxHeartbeats 0

private theorem slice10752 : BD01.scan qualifies 32 10752 = true := by decide +kernel
private theorem slice10784 : BD01.scan qualifies 32 10784 = true := by decide +kernel
private theorem slice10816 : BD01.scan qualifies 32 10816 = true := by decide +kernel
private theorem slice10848 : BD01.scan qualifies 32 10848 = true := by decide +kernel
private theorem slice10880 : BD01.scan qualifies 32 10880 = true := by decide +kernel
private theorem slice10912 : BD01.scan qualifies 32 10912 = true := by decide +kernel
private theorem slice10944 : BD01.scan qualifies 32 10944 = true := by decide +kernel
private theorem slice10976 : BD01.scan qualifies 32 10976 = true := by decide +kernel

theorem check10752 : BD01.scan qualifies 256 10752 = true :=
  (@BD01.combine qualifies 128 128 10752 (@BD01.combine qualifies 64 64 10752 (@BD01.combine qualifies 32 32 10752 slice10752 slice10784) (@BD01.combine qualifies 32 32 10816 slice10816 slice10848)) (@BD01.combine qualifies 64 64 10880 (@BD01.combine qualifies 32 32 10880 slice10880 slice10912) (@BD01.combine qualifies 32 32 10944 slice10944 slice10976)))

end BinaryDeletion.BD04
