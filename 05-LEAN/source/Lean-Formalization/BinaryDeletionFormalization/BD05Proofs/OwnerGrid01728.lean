module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice01728 : BD01.scan tile 8 1728 = true := by decide +kernel
private theorem slice01736 : BD01.scan tile 8 1736 = true := by decide +kernel
private theorem slice01744 : BD01.scan tile 8 1744 = true := by decide +kernel
private theorem slice01752 : BD01.scan tile 8 1752 = true := by decide +kernel
private theorem slice01760 : BD01.scan tile 8 1760 = true := by decide +kernel
private theorem slice01768 : BD01.scan tile 8 1768 = true := by decide +kernel
private theorem slice01776 : BD01.scan tile 8 1776 = true := by decide +kernel
private theorem slice01784 : BD01.scan tile 8 1784 = true := by decide +kernel

theorem checkOwnerGrid01728 : BD01.scan tile 64 1728 = true :=
  (@BD01.combine tile 32 32 1728 (@BD01.combine tile 16 16 1728 (@BD01.combine tile 8 8 1728 slice01728 slice01736) (@BD01.combine tile 8 8 1744 slice01744 slice01752)) (@BD01.combine tile 16 16 1760 (@BD01.combine tile 8 8 1760 slice01760 slice01768) (@BD01.combine tile 8 8 1776 slice01776 slice01784)))

end BinaryDeletion.BD05
