module

public import BinaryDeletionFormalization.BD04Weights

public section
namespace BinaryDeletion.BD04

set_option maxRecDepth 24000
set_option maxHeartbeats 0

private theorem slice12544 : BD01.scan qualifies 32 12544 = true := by decide +kernel
private theorem slice12576 : BD01.scan qualifies 32 12576 = true := by decide +kernel
private theorem slice12608 : BD01.scan qualifies 32 12608 = true := by decide +kernel
private theorem slice12640 : BD01.scan qualifies 32 12640 = true := by decide +kernel
private theorem slice12672 : BD01.scan qualifies 32 12672 = true := by decide +kernel
private theorem slice12704 : BD01.scan qualifies 32 12704 = true := by decide +kernel
private theorem slice12736 : BD01.scan qualifies 32 12736 = true := by decide +kernel
private theorem slice12768 : BD01.scan qualifies 32 12768 = true := by decide +kernel

theorem check12544 : BD01.scan qualifies 256 12544 = true :=
  (@BD01.combine qualifies 128 128 12544 (@BD01.combine qualifies 64 64 12544 (@BD01.combine qualifies 32 32 12544 slice12544 slice12576) (@BD01.combine qualifies 32 32 12608 slice12608 slice12640)) (@BD01.combine qualifies 64 64 12672 (@BD01.combine qualifies 32 32 12672 slice12672 slice12704) (@BD01.combine qualifies 32 32 12736 slice12736 slice12768)))

end BinaryDeletion.BD04
