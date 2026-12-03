module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice07616 : BD01.scan tile 8 7616 = true := by decide +kernel
private theorem slice07624 : BD01.scan tile 8 7624 = true := by decide +kernel
private theorem slice07632 : BD01.scan tile 8 7632 = true := by decide +kernel
private theorem slice07640 : BD01.scan tile 8 7640 = true := by decide +kernel
private theorem slice07648 : BD01.scan tile 8 7648 = true := by decide +kernel
private theorem slice07656 : BD01.scan tile 8 7656 = true := by decide +kernel
private theorem slice07664 : BD01.scan tile 8 7664 = true := by decide +kernel
private theorem slice07672 : BD01.scan tile 8 7672 = true := by decide +kernel

theorem checkOwnerGrid07616 : BD01.scan tile 64 7616 = true :=
  (@BD01.combine tile 32 32 7616 (@BD01.combine tile 16 16 7616 (@BD01.combine tile 8 8 7616 slice07616 slice07624) (@BD01.combine tile 8 8 7632 slice07632 slice07640)) (@BD01.combine tile 16 16 7648 (@BD01.combine tile 8 8 7648 slice07648 slice07656) (@BD01.combine tile 8 8 7664 slice07664 slice07672)))

end BinaryDeletion.BD05
