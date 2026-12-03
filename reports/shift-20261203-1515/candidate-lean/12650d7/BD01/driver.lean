
module

import BinaryDeletionFormalization.BD01Exact
import BinaryDeletionFormalization.BD01ModelChecked
import BinaryDeletionFormalization.BD01SearchChecked

#print axioms BinaryDeletion.lower_12_3
#print axioms BinaryDeletion.isDeletionCode_iff_atMost
#print axioms BinaryDeletion.BD01.checkTree_sound
#print axioms BinaryDeletion.BD01.TableProofs.modelValid
#print axioms BinaryDeletion.BD01.rootBound
#print axioms BinaryDeletion.BD01.exactOptimum
#print axioms BinaryDeletion.BD01.maxCodeSize_12_3

#check BinaryDeletion.BD01.maxCodeSize_12_3
example : BinaryDeletion.maxCodeSize 12 3 = 12 := BinaryDeletion.BD01.maxCodeSize_12_3
