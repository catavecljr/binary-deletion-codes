module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice02048 : BD01.scan tile 8 2048 = true := by decide +kernel
private theorem slice02056 : BD01.scan tile 8 2056 = true := by decide +kernel
private theorem slice02064 : BD01.scan tile 8 2064 = true := by decide +kernel
private theorem slice02072 : BD01.scan tile 8 2072 = true := by decide +kernel
private theorem slice02080 : BD01.scan tile 8 2080 = true := by decide +kernel
private theorem slice02088 : BD01.scan tile 8 2088 = true := by decide +kernel
private theorem slice02096 : BD01.scan tile 8 2096 = true := by decide +kernel
private theorem slice02104 : BD01.scan tile 8 2104 = true := by decide +kernel

theorem checkOwnerGrid02048 : BD01.scan tile 64 2048 = true :=
  (@BD01.combine tile 32 32 2048 (@BD01.combine tile 16 16 2048 (@BD01.combine tile 8 8 2048 slice02048 slice02056) (@BD01.combine tile 8 8 2064 slice02064 slice02072)) (@BD01.combine tile 16 16 2080 (@BD01.combine tile 8 8 2080 slice02080 slice02088) (@BD01.combine tile 8 8 2096 slice02096 slice02104)))

end BinaryDeletion.BD05
