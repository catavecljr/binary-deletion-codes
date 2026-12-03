module

public import BinaryDeletionFormalization.BD04Weights

public section
namespace BinaryDeletion.BD04

set_option maxRecDepth 24000
set_option maxHeartbeats 0

private theorem slice04608 : BD01.scan qualifies 32 4608 = true := by decide +kernel
private theorem slice04640 : BD01.scan qualifies 32 4640 = true := by decide +kernel
private theorem slice04672 : BD01.scan qualifies 32 4672 = true := by decide +kernel
private theorem slice04704 : BD01.scan qualifies 32 4704 = true := by decide +kernel
private theorem slice04736 : BD01.scan qualifies 32 4736 = true := by decide +kernel
private theorem slice04768 : BD01.scan qualifies 32 4768 = true := by decide +kernel
private theorem slice04800 : BD01.scan qualifies 32 4800 = true := by decide +kernel
private theorem slice04832 : BD01.scan qualifies 32 4832 = true := by decide +kernel

theorem check04608 : BD01.scan qualifies 256 4608 = true :=
  (@BD01.combine qualifies 128 128 4608 (@BD01.combine qualifies 64 64 4608 (@BD01.combine qualifies 32 32 4608 slice04608 slice04640) (@BD01.combine qualifies 32 32 4672 slice04672 slice04704)) (@BD01.combine qualifies 64 64 4736 (@BD01.combine qualifies 32 32 4736 slice04736 slice04768) (@BD01.combine qualifies 32 32 4800 slice04800 slice04832)))

end BinaryDeletion.BD04
