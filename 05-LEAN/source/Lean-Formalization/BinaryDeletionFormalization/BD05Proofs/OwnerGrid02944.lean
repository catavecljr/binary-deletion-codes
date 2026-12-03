module

public import BinaryDeletionFormalization.BD05Grid

public section
namespace BinaryDeletion.BD05

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem slice02944 : BD01.scan tile 8 2944 = true := by decide +kernel
private theorem slice02952 : BD01.scan tile 8 2952 = true := by decide +kernel
private theorem slice02960 : BD01.scan tile 8 2960 = true := by decide +kernel
private theorem slice02968 : BD01.scan tile 8 2968 = true := by decide +kernel
private theorem slice02976 : BD01.scan tile 8 2976 = true := by decide +kernel
private theorem slice02984 : BD01.scan tile 8 2984 = true := by decide +kernel
private theorem slice02992 : BD01.scan tile 8 2992 = true := by decide +kernel
private theorem slice03000 : BD01.scan tile 8 3000 = true := by decide +kernel

theorem checkOwnerGrid02944 : BD01.scan tile 64 2944 = true :=
  (@BD01.combine tile 32 32 2944 (@BD01.combine tile 16 16 2944 (@BD01.combine tile 8 8 2944 slice02944 slice02952) (@BD01.combine tile 8 8 2960 slice02960 slice02968)) (@BD01.combine tile 16 16 2976 (@BD01.combine tile 8 8 2976 slice02976 slice02984) (@BD01.combine tile 8 8 2992 slice02992 slice03000)))

end BinaryDeletion.BD05
