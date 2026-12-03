module

public import BinaryDeletionFormalization.BD03Data
public import BinaryDeletionFormalization.BD03OwnerValidity
import BinaryDeletionFormalization.BD03Proofs.Routes00000
import BinaryDeletionFormalization.BD03Proofs.Routes00256
import BinaryDeletionFormalization.BD03Proofs.Routes00512
import BinaryDeletionFormalization.BD03Proofs.Routes00768
import BinaryDeletionFormalization.BD03Proofs.Routes01024
import BinaryDeletionFormalization.BD03Proofs.Routes01280
import BinaryDeletionFormalization.BD03Proofs.Routes01536
import BinaryDeletionFormalization.BD03Proofs.Routes01792
import BinaryDeletionFormalization.BD03Proofs.Routes02048
import BinaryDeletionFormalization.BD03Proofs.Routes02304
import BinaryDeletionFormalization.BD03Proofs.Routes02560
import BinaryDeletionFormalization.BD03Proofs.Routes02816
import BinaryDeletionFormalization.BD03Proofs.Routes03072
import BinaryDeletionFormalization.BD03Proofs.Routes03328
import BinaryDeletionFormalization.BD03Proofs.Routes03584
import BinaryDeletionFormalization.BD03Proofs.Routes03840
import BinaryDeletionFormalization.BD03Proofs.Routes04096
import BinaryDeletionFormalization.BD03Proofs.Routes04352
import BinaryDeletionFormalization.BD03Proofs.Routes04608
import BinaryDeletionFormalization.BD03Proofs.Routes04864
import BinaryDeletionFormalization.BD03Proofs.Routes05120
import BinaryDeletionFormalization.BD03Proofs.Routes05376
import BinaryDeletionFormalization.BD03Proofs.Routes05632
import BinaryDeletionFormalization.BD03Proofs.Routes05888
import BinaryDeletionFormalization.BD03Proofs.Routes06144
import BinaryDeletionFormalization.BD03Proofs.Routes06400
import BinaryDeletionFormalization.BD03Proofs.Routes06656
import BinaryDeletionFormalization.BD03Proofs.Routes06912
import BinaryDeletionFormalization.BD03Proofs.Routes07168
import BinaryDeletionFormalization.BD03Proofs.Routes07424
import BinaryDeletionFormalization.BD03Proofs.Routes07680
import BinaryDeletionFormalization.BD03Proofs.Routes07936

public section
namespace BinaryDeletion.BD03

set_option maxRecDepth 24000
set_option maxHeartbeats 0
set_option exponentiation.threshold 65536

private theorem allRoutes : BD01.scan routes 8192 0 = true :=
  (@BD01.combine routes 4096 4096 0 (@BD01.combine routes 2048 2048 0 (@BD01.combine routes 1024 1024 0 (@BD01.combine routes 512 512 0 (@BD01.combine routes 256 256 0 checkRoutes00000 checkRoutes00256) (@BD01.combine routes 256 256 512 checkRoutes00512 checkRoutes00768)) (@BD01.combine routes 512 512 1024 (@BD01.combine routes 256 256 1024 checkRoutes01024 checkRoutes01280) (@BD01.combine routes 256 256 1536 checkRoutes01536 checkRoutes01792))) (@BD01.combine routes 1024 1024 2048 (@BD01.combine routes 512 512 2048 (@BD01.combine routes 256 256 2048 checkRoutes02048 checkRoutes02304) (@BD01.combine routes 256 256 2560 checkRoutes02560 checkRoutes02816)) (@BD01.combine routes 512 512 3072 (@BD01.combine routes 256 256 3072 checkRoutes03072 checkRoutes03328) (@BD01.combine routes 256 256 3584 checkRoutes03584 checkRoutes03840)))) (@BD01.combine routes 2048 2048 4096 (@BD01.combine routes 1024 1024 4096 (@BD01.combine routes 512 512 4096 (@BD01.combine routes 256 256 4096 checkRoutes04096 checkRoutes04352) (@BD01.combine routes 256 256 4608 checkRoutes04608 checkRoutes04864)) (@BD01.combine routes 512 512 5120 (@BD01.combine routes 256 256 5120 checkRoutes05120 checkRoutes05376) (@BD01.combine routes 256 256 5632 checkRoutes05632 checkRoutes05888))) (@BD01.combine routes 1024 1024 6144 (@BD01.combine routes 512 512 6144 (@BD01.combine routes 256 256 6144 checkRoutes06144 checkRoutes06400) (@BD01.combine routes 256 256 6656 checkRoutes06656 checkRoutes06912)) (@BD01.combine routes 512 512 7168 (@BD01.combine routes 256 256 7168 checkRoutes07168 checkRoutes07424) (@BD01.combine routes 256 256 7680 checkRoutes07680 checkRoutes07936)))))


theorem modelValid : Residual.Valid 13 4 model where
  routes i hi := BD01.scan_at allRoutes (Nat.zero_le i) (by simpa using hi)
  owners i hi := checkedOwners i hi

end BinaryDeletion.BD03
