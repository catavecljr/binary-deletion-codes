module

import BinaryDeletionFormalization.BD04Exact

example : BinaryDeletion.maxCodeSize 14 5 = 6 := BinaryDeletion.BD04.maxCodeSize_14_5

#check BinaryDeletion.BD04.maxCodeSize_14_5
#print axioms BinaryDeletion.BD04.lowerBound
#print axioms BinaryDeletion.BD04.noClique
#print axioms BinaryDeletion.BD04.exactOptimum
#print axioms BinaryDeletion.BD04.maxCodeSize_14_5
