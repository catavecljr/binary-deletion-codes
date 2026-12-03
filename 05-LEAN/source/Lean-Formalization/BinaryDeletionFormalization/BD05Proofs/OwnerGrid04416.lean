module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice04416 : BD01.scan tile 8 4416 = true := by decide +kernel
private theorem slice04424 : BD01.scan tile 8 4424 = true := by decide +kernel
private theorem slice04432 : BD01.scan tile 8 4432 = true := by decide +kernel
private theorem slice04440 : BD01.scan tile 8 4440 = true := by decide +kernel
private theorem slice04448 : BD01.scan tile 8 4448 = true := by decide +kernel
private theorem slice04456 : BD01.scan tile 8 4456 = true := by decide +kernel
private theorem slice04464 : BD01.scan tile 8 4464 = true := by decide +kernel
private theorem slice04472 : BD01.scan tile 8 4472 = true := by decide +kernel

theorem checkOwnerGrid04416 : BD01.scan tile 64 4416 = true :=
  (@BD01.combine tile 32 32 4416 (@BD01.combine tile 16 16 4416 (@BD01.combine tile 8 8 4416 slice04416 slice04424) (@BD01.combine tile 8 8 4432 slice04432 slice04440)) (@BD01.combine tile 16 16 4448 (@BD01.combine tile 8 8 4448 slice04448 slice04456) (@BD01.combine tile 8 8 4464 slice04464 slice04472)))

end BinaryDeletion.BD05
