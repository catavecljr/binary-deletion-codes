module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice02176 : BD01.scan tile 8 2176 = true := by decide +kernel
private theorem slice02184 : BD01.scan tile 8 2184 = true := by decide +kernel
private theorem slice02192 : BD01.scan tile 8 2192 = true := by decide +kernel
private theorem slice02200 : BD01.scan tile 8 2200 = true := by decide +kernel
private theorem slice02208 : BD01.scan tile 8 2208 = true := by decide +kernel
private theorem slice02216 : BD01.scan tile 8 2216 = true := by decide +kernel
private theorem slice02224 : BD01.scan tile 8 2224 = true := by decide +kernel
private theorem slice02232 : BD01.scan tile 8 2232 = true := by decide +kernel

theorem checkOwnerGrid02176 : BD01.scan tile 64 2176 = true :=
  (@BD01.combine tile 32 32 2176 (@BD01.combine tile 16 16 2176 (@BD01.combine tile 8 8 2176 slice02176 slice02184) (@BD01.combine tile 8 8 2192 slice02192 slice02200)) (@BD01.combine tile 16 16 2208 (@BD01.combine tile 8 8 2208 slice02208 slice02216) (@BD01.combine tile 8 8 2224 slice02224 slice02232)))

end BinaryDeletion.BD05
