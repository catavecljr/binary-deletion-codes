module

public import BinaryDeletionFormalization.BD04Weights

public section
namespace BinaryDeletion.BD04

set_option maxRecDepth 24000
set_option maxHeartbeats 0

private theorem slice07936 : BD01.scan qualifies 32 7936 = true := by decide +kernel
private theorem slice07968 : BD01.scan qualifies 32 7968 = true := by decide +kernel
private theorem slice08000 : BD01.scan qualifies 32 8000 = true := by decide +kernel
private theorem slice08032 : BD01.scan qualifies 32 8032 = true := by decide +kernel
private theorem slice08064 : BD01.scan qualifies 32 8064 = true := by decide +kernel
private theorem slice08096 : BD01.scan qualifies 32 8096 = true := by decide +kernel
private theorem slice08128 : BD01.scan qualifies 32 8128 = true := by decide +kernel
private theorem slice08160 : BD01.scan qualifies 32 8160 = true := by decide +kernel

theorem check07936 : BD01.scan qualifies 256 7936 = true :=
  (@BD01.combine qualifies 128 128 7936 (@BD01.combine qualifies 64 64 7936 (@BD01.combine qualifies 32 32 7936 slice07936 slice07968) (@BD01.combine qualifies 32 32 8000 slice08000 slice08032)) (@BD01.combine qualifies 64 64 8064 (@BD01.combine qualifies 32 32 8064 slice08064 slice08096) (@BD01.combine qualifies 32 32 8128 slice08128 slice08160)))

end BinaryDeletion.BD04
