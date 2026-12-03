module

public import BinaryDeletionFormalization.BD04Weights

public section
namespace BinaryDeletion.BD04

set_option maxRecDepth 24000
set_option maxHeartbeats 0

private theorem slice03840 : BD01.scan qualifies 32 3840 = true := by decide +kernel
private theorem slice03872 : BD01.scan qualifies 32 3872 = true := by decide +kernel
private theorem slice03904 : BD01.scan qualifies 32 3904 = true := by decide +kernel
private theorem slice03936 : BD01.scan qualifies 32 3936 = true := by decide +kernel
private theorem slice03968 : BD01.scan qualifies 32 3968 = true := by decide +kernel
private theorem slice04000 : BD01.scan qualifies 32 4000 = true := by decide +kernel
private theorem slice04032 : BD01.scan qualifies 32 4032 = true := by decide +kernel
private theorem slice04064 : BD01.scan qualifies 32 4064 = true := by decide +kernel

theorem check03840 : BD01.scan qualifies 256 3840 = true :=
  (@BD01.combine qualifies 128 128 3840 (@BD01.combine qualifies 64 64 3840 (@BD01.combine qualifies 32 32 3840 slice03840 slice03872) (@BD01.combine qualifies 32 32 3904 slice03904 slice03936)) (@BD01.combine qualifies 64 64 3968 (@BD01.combine qualifies 32 32 3968 slice03968 slice04000) (@BD01.combine qualifies 32 32 4032 slice04032 slice04064)))

end BinaryDeletion.BD04
