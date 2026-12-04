# BD-01 original-byte Lean replay

This branch runs the original frozen `(12,3)` search tree on standard GitHub-hosted Linux runners. Four complete subtrees calibrate the pinned Lean environment, and 96 disjoint groups of root branches build with up to 16 jobs at once. Each worker checks its generated proof terms in Lean. The assembly job imports the checked objects from the same workflow run, verifies the complete byte count, and audits the no-clique and optimum theorems.

The preparation step checks the original ball and tree hashes and matches every regenerated root interval against the checked-in index. The graph job compares Lean's byte exports with the repository originals, recompiles the graph and degree proofs, and runs the independent Python replay. The sharding script also checks that the groups do not share generated proof modules. The checked root intervals include the branches already covered in the local Windows replay so that the hosted conclusion has one source commit and toolchain.

Run history is under **BD-01 original-byte Lean replay**. The final job publishes the source commit, theorem types, and axiom output in `bd01-frozen-exact`.
