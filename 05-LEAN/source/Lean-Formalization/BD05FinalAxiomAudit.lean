module

import BinaryDeletionFormalization.BD05Exact

example : BinaryDeletion.maxCodeSize 15 5 = 7 := BinaryDeletion.BD05.maxCodeSize_15_5

#check BinaryDeletion.BD05.maxCodeSize_15_5
#print axioms BinaryDeletion.BD05.lowerBound
#print axioms BinaryDeletion.BD05.noClique
#print axioms BinaryDeletion.BD05.exactOptimum
#print axioms BinaryDeletion.BD05.maxCodeSize_15_5
