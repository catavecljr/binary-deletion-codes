module

public import BinaryDeletionFormalization.BD04Weights

public section
namespace BinaryDeletion.BD04

set_option maxRecDepth 24000
set_option maxHeartbeats 0

private theorem slice07680 : BD01.scan qualifies 32 7680 = true := by decide +kernel
private theorem slice07712 : BD01.scan qualifies 32 7712 = true := by decide +kernel
private theorem slice07744 : BD01.scan qualifies 32 7744 = true := by decide +kernel
private theorem slice07776 : BD01.scan qualifies 32 7776 = true := by decide +kernel
private theorem slice07808 : BD01.scan qualifies 32 7808 = true := by decide +kernel
private theorem slice07840 : BD01.scan qualifies 32 7840 = true := by decide +kernel
private theorem slice07872 : BD01.scan qualifies 32 7872 = true := by decide +kernel
private theorem slice07904 : BD01.scan qualifies 32 7904 = true := by decide +kernel

theorem check07680 : BD01.scan qualifies 256 7680 = true :=
  (@BD01.combine qualifies 128 128 7680 (@BD01.combine qualifies 64 64 7680 (@BD01.combine qualifies 32 32 7680 slice07680 slice07712) (@BD01.combine qualifies 32 32 7744 slice07744 slice07776)) (@BD01.combine qualifies 64 64 7808 (@BD01.combine qualifies 32 32 7808 slice07808 slice07840) (@BD01.combine qualifies 32 32 7872 slice07872 slice07904)))

end BinaryDeletion.BD04
