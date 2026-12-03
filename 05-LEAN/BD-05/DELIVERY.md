# BD-05 independent kernel replay

On 3 December 2026 at 18:05 Beijing time, the Ubuntu runner completed a clean build of `BinaryDeletion.BD05.maxCodeSize_15_5 : BinaryDeletion.maxCodeSize 15 5 = 7` on candidate `12650d7c729e6e164ac32cf7dff0a2c94c4f7e50`. The build began with an empty project object directory and used Lean 4.36.0. [Hosted job](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47078529747/job/144156031629) · [Candidate and artifact identity](../../reports/shift-20261203-1515/candidate-lean/12650d7/BD05/github.json)

| Check | Evidence |
|---|---|
| Colour coverage and root | The build produced objects for `ResidualColourCover`, `BD05Root`, all five root colours, and `BD05Search`. The ordered lists from the 159 search groups concatenate to the 1,268 distinct root branches. [Coverage inventory](../../reports/shift-20261203-1515/candidate-lean/12650d7/BD05/bd05-coverage.log) |
| Kernel build | `lake --fail-fast build BinaryDeletionFormalization.BD05Exact` exited 0. Lake reported 2,473 jobs. [Raw build output](../../reports/shift-20261203-1515/candidate-lean/12650d7/BD05/build.log) |
| Final type and axioms | The type probe and `lake env lean BD05FinalAxiomAudit.lean` each exited 0. Lean listed `propext`, `Classical.choice` and `Quot.sound` for the final theorem and each of its three audited supporting theorems. [Type](../../reports/shift-20261203-1515/candidate-lean/12650d7/BD05/type.log) · [Raw axioms](../../reports/shift-20261203-1515/candidate-lean/12650d7/BD05/axioms.log) · [Command receipts](../../reports/shift-20261203-1515/candidate-lean/12650d7/BD05/commands.log) |

The artifact ZIP has SHA-256 `d242f0a9b12cfe8198971b81d14a4e22437732e13ea3cac91b639d799de96214`. Its Lean source tree is `cf5eaccb64e95c8a80959c67fd24843f3b7bab18`. The Lean replay checks the structured colour and search certificates. The [case guide](README.md) identifies the separate Python replay of the 2,668-node frozen byte tree. [Artifact file hashes](../../reports/shift-20261203-1515/candidate-lean/12650d7/BD05/SHA256SUMS)
