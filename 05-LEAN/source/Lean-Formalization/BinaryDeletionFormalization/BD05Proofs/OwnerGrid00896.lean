module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice00896 : BD01.scan tile 8 896 = true := by decide +kernel
private theorem slice00904 : BD01.scan tile 8 904 = true := by decide +kernel
private theorem slice00912 : BD01.scan tile 8 912 = true := by decide +kernel
private theorem slice00920 : BD01.scan tile 8 920 = true := by decide +kernel
private theorem slice00928 : BD01.scan tile 8 928 = true := by decide +kernel
private theorem slice00936 : BD01.scan tile 8 936 = true := by decide +kernel
private theorem slice00944 : BD01.scan tile 8 944 = true := by decide +kernel
private theorem slice00952 : BD01.scan tile 8 952 = true := by decide +kernel

theorem checkOwnerGrid00896 : BD01.scan tile 64 896 = true :=
  (@BD01.combine tile 32 32 896 (@BD01.combine tile 16 16 896 (@BD01.combine tile 8 8 896 slice00896 slice00904) (@BD01.combine tile 8 8 912 slice00912 slice00920)) (@BD01.combine tile 16 16 928 (@BD01.combine tile 8 8 928 slice00928 slice00936) (@BD01.combine tile 8 8 944 slice00944 slice00952)))

end BinaryDeletion.BD05
