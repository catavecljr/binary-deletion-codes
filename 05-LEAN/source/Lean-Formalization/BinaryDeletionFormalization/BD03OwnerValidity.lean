module

public import BinaryDeletionFormalization.BD03Grid
import BinaryDeletionFormalization.BD03Proofs.OwnerGrid00000
import BinaryDeletionFormalization.BD03Proofs.OwnerGrid00064
import BinaryDeletionFormalization.BD03Proofs.OwnerGrid00128
import BinaryDeletionFormalization.BD03Proofs.OwnerGrid00192
import BinaryDeletionFormalization.BD03Proofs.OwnerGrid00256
import BinaryDeletionFormalization.BD03Proofs.OwnerGrid00320
import BinaryDeletionFormalization.BD03Proofs.OwnerGrid00384
import BinaryDeletionFormalization.BD03Proofs.OwnerGrid00448
import BinaryDeletionFormalization.BD03Proofs.OwnerGrid00512
import BinaryDeletionFormalization.BD03Proofs.OwnerGrid00576
import BinaryDeletionFormalization.BD03Proofs.OwnerGrid00640
import BinaryDeletionFormalization.BD03Proofs.OwnerGrid00704
import BinaryDeletionFormalization.BD03Proofs.OwnerGrid00768
import BinaryDeletionFormalization.BD03Proofs.OwnerGrid00832
import BinaryDeletionFormalization.BD03Proofs.OwnerGrid00896
import BinaryDeletionFormalization.BD03Proofs.OwnerGrid00960
import BinaryDeletionFormalization.BD03Proofs.OwnerFits00000
import BinaryDeletionFormalization.BD03Proofs.OwnerFits00128
import BinaryDeletionFormalization.BD03Proofs.OwnerFits00256
import BinaryDeletionFormalization.BD03Proofs.OwnerFits00384

public section
namespace BinaryDeletion.BD03

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem allGrid : BD01.scan tile 1024 0 = true :=
  (@BD01.combine tile 512 512 0 (@BD01.combine tile 256 256 0 (@BD01.combine tile 128 128 0 (@BD01.combine tile 64 64 0 checkOwnerGrid00000 checkOwnerGrid00064) (@BD01.combine tile 64 64 128 checkOwnerGrid00128 checkOwnerGrid00192)) (@BD01.combine tile 128 128 256 (@BD01.combine tile 64 64 256 checkOwnerGrid00256 checkOwnerGrid00320) (@BD01.combine tile 64 64 384 checkOwnerGrid00384 checkOwnerGrid00448))) (@BD01.combine tile 256 256 512 (@BD01.combine tile 128 128 512 (@BD01.combine tile 64 64 512 checkOwnerGrid00512 checkOwnerGrid00576) (@BD01.combine tile 64 64 640 checkOwnerGrid00640 checkOwnerGrid00704)) (@BD01.combine tile 128 128 768 (@BD01.combine tile 64 64 768 checkOwnerGrid00768 checkOwnerGrid00832) (@BD01.combine tile 64 64 896 checkOwnerGrid00896 checkOwnerGrid00960))))

private theorem allFits : BD01.scan ownerFits 512 0 = true :=
  (@BD01.combine ownerFits 256 256 0 (@BD01.combine ownerFits 128 128 0 checkOwnerFits00000 checkOwnerFits00128) (@BD01.combine ownerFits 128 128 256 checkOwnerFits00256 checkOwnerFits00384))

theorem checkedOwners (i : Nat) (hi : i < 512) : owners i = true := by
  apply Residual.ownerOfBlocks (rows := 128) (cols := 8) (by decide +kernel) ?_ ?_ i hi
  · intro o ho
    exact of_decide_eq_true (BD01.scan_at allFits (Nat.zero_le o) (by simpa using ho))
  · intro r hr c hc
    have h := BD01.scan_at allGrid (Nat.zero_le (8 * r + c)) (by omega)
    have hd : (8 * r + c) / 8 = r := by omega
    have hm : (8 * r + c) % 8 = c := by omega
    simpa [tile, hd, hm] using h

end BinaryDeletion.BD03
