module

public import BinaryDeletionFormalization.BD04Weights

public section
namespace BinaryDeletion.BD04

set_option maxRecDepth 24000
set_option maxHeartbeats 0

private theorem slice03584 : BD01.scan qualifies 32 3584 = true := by decide +kernel
private theorem slice03616 : BD01.scan qualifies 32 3616 = true := by decide +kernel
private theorem slice03648 : BD01.scan qualifies 32 3648 = true := by decide +kernel
private theorem slice03680 : BD01.scan qualifies 32 3680 = true := by decide +kernel
private theorem slice03712 : BD01.scan qualifies 32 3712 = true := by decide +kernel
private theorem slice03744 : BD01.scan qualifies 32 3744 = true := by decide +kernel
private theorem slice03776 : BD01.scan qualifies 32 3776 = true := by decide +kernel
private theorem slice03808 : BD01.scan qualifies 32 3808 = true := by decide +kernel

theorem check03584 : BD01.scan qualifies 256 3584 = true :=
  (@BD01.combine qualifies 128 128 3584 (@BD01.combine qualifies 64 64 3584 (@BD01.combine qualifies 32 32 3584 slice03584 slice03616) (@BD01.combine qualifies 32 32 3648 slice03648 slice03680)) (@BD01.combine qualifies 64 64 3712 (@BD01.combine qualifies 32 32 3712 slice03712 slice03744) (@BD01.combine qualifies 32 32 3776 slice03776 slice03808)))

end BinaryDeletion.BD04
