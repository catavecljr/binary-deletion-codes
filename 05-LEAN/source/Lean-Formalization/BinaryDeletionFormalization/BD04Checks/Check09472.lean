module

public import BinaryDeletionFormalization.BD04Weights

public section
namespace BinaryDeletion.BD04

set_option maxRecDepth 24000
set_option maxHeartbeats 0

private theorem slice09472 : BD01.scan qualifies 32 9472 = true := by decide +kernel
private theorem slice09504 : BD01.scan qualifies 32 9504 = true := by decide +kernel
private theorem slice09536 : BD01.scan qualifies 32 9536 = true := by decide +kernel
private theorem slice09568 : BD01.scan qualifies 32 9568 = true := by decide +kernel
private theorem slice09600 : BD01.scan qualifies 32 9600 = true := by decide +kernel
private theorem slice09632 : BD01.scan qualifies 32 9632 = true := by decide +kernel
private theorem slice09664 : BD01.scan qualifies 32 9664 = true := by decide +kernel
private theorem slice09696 : BD01.scan qualifies 32 9696 = true := by decide +kernel

theorem check09472 : BD01.scan qualifies 256 9472 = true :=
  (@BD01.combine qualifies 128 128 9472 (@BD01.combine qualifies 64 64 9472 (@BD01.combine qualifies 32 32 9472 slice09472 slice09504) (@BD01.combine qualifies 32 32 9536 slice09536 slice09568)) (@BD01.combine qualifies 64 64 9600 (@BD01.combine qualifies 32 32 9600 slice09600 slice09632) (@BD01.combine qualifies 32 32 9664 slice09664 slice09696)))

end BinaryDeletion.BD04
