module

public import BinaryDeletionFormalization.BD04Weights

public section
namespace BinaryDeletion.BD04

set_option maxRecDepth 24000
set_option maxHeartbeats 0

private theorem slice12032 : BD01.scan qualifies 32 12032 = true := by decide +kernel
private theorem slice12064 : BD01.scan qualifies 32 12064 = true := by decide +kernel
private theorem slice12096 : BD01.scan qualifies 32 12096 = true := by decide +kernel
private theorem slice12128 : BD01.scan qualifies 32 12128 = true := by decide +kernel
private theorem slice12160 : BD01.scan qualifies 32 12160 = true := by decide +kernel
private theorem slice12192 : BD01.scan qualifies 32 12192 = true := by decide +kernel
private theorem slice12224 : BD01.scan qualifies 32 12224 = true := by decide +kernel
private theorem slice12256 : BD01.scan qualifies 32 12256 = true := by decide +kernel

theorem check12032 : BD01.scan qualifies 256 12032 = true :=
  (@BD01.combine qualifies 128 128 12032 (@BD01.combine qualifies 64 64 12032 (@BD01.combine qualifies 32 32 12032 slice12032 slice12064) (@BD01.combine qualifies 32 32 12096 slice12096 slice12128)) (@BD01.combine qualifies 64 64 12160 (@BD01.combine qualifies 32 32 12160 slice12160 slice12192) (@BD01.combine qualifies 32 32 12224 slice12224 slice12256)))

end BinaryDeletion.BD04
