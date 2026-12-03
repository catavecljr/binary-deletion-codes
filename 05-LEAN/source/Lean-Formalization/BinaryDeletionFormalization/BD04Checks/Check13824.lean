module

public import BinaryDeletionFormalization.BD04Weights

public section
namespace BinaryDeletion.BD04

set_option maxRecDepth 24000
set_option maxHeartbeats 0

private theorem slice13824 : BD01.scan qualifies 32 13824 = true := by decide +kernel
private theorem slice13856 : BD01.scan qualifies 32 13856 = true := by decide +kernel
private theorem slice13888 : BD01.scan qualifies 32 13888 = true := by decide +kernel
private theorem slice13920 : BD01.scan qualifies 32 13920 = true := by decide +kernel
private theorem slice13952 : BD01.scan qualifies 32 13952 = true := by decide +kernel
private theorem slice13984 : BD01.scan qualifies 32 13984 = true := by decide +kernel
private theorem slice14016 : BD01.scan qualifies 32 14016 = true := by decide +kernel
private theorem slice14048 : BD01.scan qualifies 32 14048 = true := by decide +kernel

theorem check13824 : BD01.scan qualifies 256 13824 = true :=
  (@BD01.combine qualifies 128 128 13824 (@BD01.combine qualifies 64 64 13824 (@BD01.combine qualifies 32 32 13824 slice13824 slice13856) (@BD01.combine qualifies 32 32 13888 slice13888 slice13920)) (@BD01.combine qualifies 64 64 13952 (@BD01.combine qualifies 32 32 13952 slice13952 slice13984) (@BD01.combine qualifies 32 32 14016 slice14016 slice14048)))

end BinaryDeletion.BD04
