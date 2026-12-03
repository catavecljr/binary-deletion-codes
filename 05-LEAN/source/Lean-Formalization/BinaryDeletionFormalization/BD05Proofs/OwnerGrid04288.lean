module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice04288 : BD01.scan tile 8 4288 = true := by decide +kernel
private theorem slice04296 : BD01.scan tile 8 4296 = true := by decide +kernel
private theorem slice04304 : BD01.scan tile 8 4304 = true := by decide +kernel
private theorem slice04312 : BD01.scan tile 8 4312 = true := by decide +kernel
private theorem slice04320 : BD01.scan tile 8 4320 = true := by decide +kernel
private theorem slice04328 : BD01.scan tile 8 4328 = true := by decide +kernel
private theorem slice04336 : BD01.scan tile 8 4336 = true := by decide +kernel
private theorem slice04344 : BD01.scan tile 8 4344 = true := by decide +kernel

theorem checkOwnerGrid04288 : BD01.scan tile 64 4288 = true :=
  (@BD01.combine tile 32 32 4288 (@BD01.combine tile 16 16 4288 (@BD01.combine tile 8 8 4288 slice04288 slice04296) (@BD01.combine tile 8 8 4304 slice04304 slice04312)) (@BD01.combine tile 16 16 4320 (@BD01.combine tile 8 8 4320 slice04320 slice04328) (@BD01.combine tile 8 8 4336 slice04336 slice04344)))

end BinaryDeletion.BD05
