module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice02240 : BD01.scan tile 8 2240 = true := by decide +kernel
private theorem slice02248 : BD01.scan tile 8 2248 = true := by decide +kernel
private theorem slice02256 : BD01.scan tile 8 2256 = true := by decide +kernel
private theorem slice02264 : BD01.scan tile 8 2264 = true := by decide +kernel
private theorem slice02272 : BD01.scan tile 8 2272 = true := by decide +kernel
private theorem slice02280 : BD01.scan tile 8 2280 = true := by decide +kernel
private theorem slice02288 : BD01.scan tile 8 2288 = true := by decide +kernel
private theorem slice02296 : BD01.scan tile 8 2296 = true := by decide +kernel

theorem checkOwnerGrid02240 : BD01.scan tile 64 2240 = true :=
  (@BD01.combine tile 32 32 2240 (@BD01.combine tile 16 16 2240 (@BD01.combine tile 8 8 2240 slice02240 slice02248) (@BD01.combine tile 8 8 2256 slice02256 slice02264)) (@BD01.combine tile 16 16 2272 (@BD01.combine tile 8 8 2272 slice02272 slice02280) (@BD01.combine tile 8 8 2288 slice02288 slice02296)))

end BinaryDeletion.BD05
