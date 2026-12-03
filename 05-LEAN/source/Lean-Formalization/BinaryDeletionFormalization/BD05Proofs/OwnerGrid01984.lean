module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice01984 : BD01.scan tile 8 1984 = true := by decide +kernel
private theorem slice01992 : BD01.scan tile 8 1992 = true := by decide +kernel
private theorem slice02000 : BD01.scan tile 8 2000 = true := by decide +kernel
private theorem slice02008 : BD01.scan tile 8 2008 = true := by decide +kernel
private theorem slice02016 : BD01.scan tile 8 2016 = true := by decide +kernel
private theorem slice02024 : BD01.scan tile 8 2024 = true := by decide +kernel
private theorem slice02032 : BD01.scan tile 8 2032 = true := by decide +kernel
private theorem slice02040 : BD01.scan tile 8 2040 = true := by decide +kernel

theorem checkOwnerGrid01984 : BD01.scan tile 64 1984 = true :=
  (@BD01.combine tile 32 32 1984 (@BD01.combine tile 16 16 1984 (@BD01.combine tile 8 8 1984 slice01984 slice01992) (@BD01.combine tile 8 8 2000 slice02000 slice02008)) (@BD01.combine tile 16 16 2016 (@BD01.combine tile 8 8 2016 slice02016 slice02024) (@BD01.combine tile 8 8 2032 slice02032 slice02040)))

end BinaryDeletion.BD05
