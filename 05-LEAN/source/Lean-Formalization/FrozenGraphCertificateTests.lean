import BinaryDeletionFormalization.FrozenGraphCertificate

open BinaryDeletion.FrozenGraphCertificate

private def atIndex (a : Array Nat) (i : Nat) : Nat := a[i]?.getD 0
private def masks := atIndex #[1, 2, 3, 4]
private def order := atIndex #[3, 0, 1, 2]
private def inverse := atIndex #[1, 2, 3, 0]
private def rows := atIndex #[14, 5, 3, 1]
private def degrees := atIndex #[3, 2, 2, 1]

example : (List.range 4).all (fun i => checkCells masks order rows i 0 4) = true := by decide +kernel
example : (List.range 4).all (fun i => checkDegree rows degrees 4 i) = true := by decide +kernel
example : (List.range 4).all (fun i => checkRank order inverse degrees 4 i) = true := by decide +kernel
example : checkCells masks order (atIndex #[12, 5, 3, 1]) 0 0 4 = false := by decide +kernel
example : checkDegree rows (atIndex #[2, 2, 2, 1]) 4 0 = false := by decide +kernel
example : checkRank (atIndex #[3, 1, 0, 2]) (atIndex #[2, 1, 3, 0]) degrees 4 1 = false := by decide +kernel

#print axioms BinaryDeletion.FrozenGraphCertificate.row_sound
#print axioms BinaryDeletion.FrozenGraphCertificate.degree_sound
#print axioms BinaryDeletion.FrozenGraphCertificate.order_injective
#print axioms BinaryDeletion.FrozenGraphCertificate.order_surjective
