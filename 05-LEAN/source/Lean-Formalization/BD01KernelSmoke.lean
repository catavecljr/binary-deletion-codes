
import BinaryDeletionFormalization

open BinaryDeletion.BD01

set_option maxRecDepth 20000
set_option maxHeartbeats 0
set_option exponentiation.threshold 8192

theorem bd01_word_table_sample : scan (wordsOK model) 16 0 = true := by decide +kernel
theorem bd01_route_sample : scan (routeOK model) 32 0 = true := by decide +kernel
theorem bd01_owner_sample : scan (ownersOK model) 1 0 = true := by decide +kernel
theorem bd01_edge_sample : scan (edgesOK model) 2 0 = true := by decide +kernel
theorem bd01_root50_sample : topCheck 50 = true := by decide +kernel

#print axioms bd01_word_table_sample
#print axioms bd01_route_sample
#print axioms bd01_owner_sample
#print axioms bd01_edge_sample
#print axioms bd01_root50_sample
