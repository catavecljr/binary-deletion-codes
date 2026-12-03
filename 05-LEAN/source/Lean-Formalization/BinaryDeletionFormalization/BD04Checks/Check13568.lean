module

public import BinaryDeletionFormalization.BD04Weights

public section
namespace BinaryDeletion.BD04

set_option maxRecDepth 24000
set_option maxHeartbeats 0

private theorem slice13568 : BD01.scan qualifies 32 13568 = true := by decide +kernel
private theorem slice13600 : BD01.scan qualifies 32 13600 = true := by decide +kernel
private theorem slice13632 : BD01.scan qualifies 32 13632 = true := by decide +kernel
private theorem slice13664 : BD01.scan qualifies 32 13664 = true := by decide +kernel
private theorem slice13696 : BD01.scan qualifies 32 13696 = true := by decide +kernel
private theorem slice13728 : BD01.scan qualifies 32 13728 = true := by decide +kernel
private theorem slice13760 : BD01.scan qualifies 32 13760 = true := by decide +kernel
private theorem slice13792 : BD01.scan qualifies 32 13792 = true := by decide +kernel

theorem check13568 : BD01.scan qualifies 256 13568 = true :=
  (@BD01.combine qualifies 128 128 13568 (@BD01.combine qualifies 64 64 13568 (@BD01.combine qualifies 32 32 13568 slice13568 slice13600) (@BD01.combine qualifies 32 32 13632 slice13632 slice13664)) (@BD01.combine qualifies 64 64 13696 (@BD01.combine qualifies 32 32 13696 slice13696 slice13728) (@BD01.combine qualifies 32 32 13760 slice13760 slice13792)))

end BinaryDeletion.BD04
