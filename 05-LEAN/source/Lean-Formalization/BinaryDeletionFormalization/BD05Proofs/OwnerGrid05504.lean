module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice05504 : BD01.scan tile 8 5504 = true := by decide +kernel
private theorem slice05512 : BD01.scan tile 8 5512 = true := by decide +kernel
private theorem slice05520 : BD01.scan tile 8 5520 = true := by decide +kernel
private theorem slice05528 : BD01.scan tile 8 5528 = true := by decide +kernel
private theorem slice05536 : BD01.scan tile 8 5536 = true := by decide +kernel
private theorem slice05544 : BD01.scan tile 8 5544 = true := by decide +kernel
private theorem slice05552 : BD01.scan tile 8 5552 = true := by decide +kernel
private theorem slice05560 : BD01.scan tile 8 5560 = true := by decide +kernel

theorem checkOwnerGrid05504 : BD01.scan tile 64 5504 = true :=
  (@BD01.combine tile 32 32 5504 (@BD01.combine tile 16 16 5504 (@BD01.combine tile 8 8 5504 slice05504 slice05512) (@BD01.combine tile 8 8 5520 slice05520 slice05528)) (@BD01.combine tile 16 16 5536 (@BD01.combine tile 8 8 5536 slice05536 slice05544) (@BD01.combine tile 8 8 5552 slice05552 slice05560)))

end BinaryDeletion.BD05
