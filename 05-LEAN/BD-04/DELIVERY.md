# BD-04 review for the planned v0.5.0 release

**Result.** Six is the largest number of binary words of length 14 that can correct up to five arbitrary deletions. The unconditional Lean statement is `BinaryDeletion.BD04.maxCodeSize_14_5 : maxCodeSize 14 5 = 6`. A Python checker independently reconstructs the compatibility graph and replays a finite certificate for the same bound. [Case guide](README.md) · [Lean theorem](../source/Lean-Formalization/BinaryDeletionFormalization/BD04Exact.lean)

**Release status.** The project schedules BD-04 for v0.5.0, following BD-03 in v0.4.0 and preceding BD-05 in v0.6.0. This report collects BD-04 review material. The public baseline for the Python certificate is v0.1.0. The Lean proof and archived axiom output entered the research branch in commit `015c9eacc`. The release decision, tag and GitHub Release are separate publication steps. [Changelog](../../CHANGELOG.md) · [Case schedule](../PROGRESS.md) · [Published baseline](https://github.com/catavecljr/binary-deletion-codes/releases/tag/v0.1.0) · [BD-04 proof commit](https://github.com/catavecljr/binary-deletion-codes/commit/015c9eacc5293f886a3c1ab3cddc641fcecd6d95)

## Why the optimum is six

For a word of length 14, consider all length-nine subsequences obtained by retaining nine positions. Two words are distinguishable after up to five deletions exactly when these sets are disjoint. The six-word construction has 434 distinct length-nine outputs in total. Its maximum longest common subsequence over all 15 pairs is eight, so it attains the lower bound. [Codewords](../../02-CONSTRUCTIONS/CODEWORDS.json) · [Case certificate](../../03-VERIFIER/original/DC/certificate/case_14_5.json)

The Lean upper bound assigns nonnegative integer weights to 166 length-nine outputs. Across all 16,384 input words, the proof checks that every deletion ball avoiding the all-zero and all-one outputs has weight at least 10,003. Five disjoint balls of this kind would use at least 50,015 units, exceeding the total weight of 47,900. At most four balls can therefore avoid both constant outputs. Each of the two constant outputs can occur in at most one further ball of a code, giving at most six codewords in total. [Weight table](../source/Lean-Formalization/BinaryDeletionFormalization/BD04Weights.lean) · [Range checks](../source/Lean-Formalization/BinaryDeletionFormalization/BD04Checks) · [Weighted cover lemma](../source/Lean-Formalization/BinaryDeletionFormalization/OutputCover.lean)

## Independent Python replay

Run the following command from the repository root with Python 3.12 or later.

```sh
python -B 03-VERIFIER/independent/audit.py --case 14 5
```

The review replay exited with code 0. It reconstructed 9,438 residual vertices and 1,200,868 edges and consumed all 48 nodes of the certificate excluding a clique of size five. The SHA-256 of the replayed tree was `5bf90435cd45d0475cbb0ace7e7e3a672ed2a3a4984ad3e8624d8878725a9c2e`. [Original replay log, including exit code](../../reports/shift-20261203-1515/python-certificates.log) · [Independent checker](../../03-VERIFIER/independent/audit.py) · [Certificate metadata](../../03-VERIFIER/original/DC/certificate/proof_tree_14_5.json) · [Proof-tree bytes](../../03-VERIFIER/original/DC/certificate/no_clique_tree_14_5.bin) · [Candidate balls](../../03-VERIFIER/original/DC/certificate/balls_14_5.bin)

## Lean build and archived axiom audit

From the repository root, in an environment with the project's pinned Lean toolchain and dependencies, run the following commands. [Toolchain](../source/Lean-Formalization/lean-toolchain) · [Dependency lock](../source/Lean-Formalization/lake-manifest.json)

```sh
cd 05-LEAN/source/Lean-Formalization
lake build BinaryDeletionFormalization.BD04Exact
lake env lean BD04FinalAxiomAudit.lean
```

The archived audit reports exactly `propext`, `Classical.choice` and `Quot.sound` for each declaration below. The Windows recheck documented on the research branch rebuilt all 64 weight-check shards from an empty instance cache. [Audit input](../source/Lean-Formalization/BD04FinalAxiomAudit.lean) · [Archived output](axioms.log)

| Declaration in `BinaryDeletion.BD04` | Statement checked |
| --- | --- |
| `lowerBound` | A valid six-word code exists. |
| `noClique` | Five pairwise disjoint residual deletion balls are impossible. |
| `exactOptimum` | The six-word witness attains the upper bound on every valid code. |
| `maxCodeSize_14_5` | The maximum cardinality is six. |

## Independent Linux recheck on PR #3

On 3 December 2026 at 16:57 Beijing time, job 144128930093 succeeded on Ubuntu with Lean 4.36.0 and Lake 5.0.0-src+611c117. The checkout was the PR test merge `e600f7414d9520f6ba5720daf53ccf398845d3dd`. Its parents were research commit `2566f3c` and PR #3 head `e98a8f6`. Across that checkout, research commit and PR #1 integration commit `b0fa3d5e40438f94dead7d377679ffded0d2c409`, the full Lean project directory has Git tree ID `cf5eaccb64e95c8a80959c67fd24843f3b7bab18`. The Python verifier and constructions also match the earlier Python replay checkout. A release-candidate job can use these comparisons while recording its own tested SHA. [Linux job](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47070661659/job/144128930093) · [Checkout log excerpts, artifact digest and source comparison](../../reports/shift-20261203-1515/bd04/verification.log)

The runner restored the pinned upstream Lake configuration, installed the pinned toolchain and fetched the requested Mathlib modules. It then ran the two commands above with combined output piped to `tee`. The runner used Bash with `-e -o pipefail`, and both steps succeeded, which entails exit code 0 for each Lean/Lake invocation. The following validator also exited 0. GitHub records step conclusions; the workflow did not print numeric exit codes. [Tested workflow](https://github.com/catavecljr/binary-deletion-codes/blob/e600f7414d9520f6ba5720daf53ccf398845d3dd/.github/workflows/lean-audit.yml)

```sh
python "$GITHUB_WORKSPACE/.github/scripts/check-lean-audit.py" "$TARGET" "$RUNNER_TEMP/axioms.log"
```

The build log lists all 64 distinct BD04Checks modules and `BD04Exact`. The audit prints the theorem type and all four axiom lists. Both files below are byte-for-byte copies of the hosted artifact `lean-BD04-1` (ID 15701503563). The downloaded ZIP matched GitHub's SHA-256 `a74a7e4bca65f56dd82ac64dbef0484d2899fb80adebd6ebaab4a6b693b5e487`. [Raw build output](../../reports/shift-20261203-1515/bd04/build.log) · [Raw type and axiom output](../../reports/shift-20261203-1515/bd04/axioms.log) · [Hosted artifact](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47070661659/artifacts/15701503563)

Python consumed the 48-node frozen byte tree. Lean established the bound with its integer weights and 64 structured checks. This is the verification path for `v0.5.0`. Kernel validation of the frozen bytes is a `v1.0.0` requirement. [Release criteria](../RELEASE-ACCEPTANCE.md)

## Post-merge and candidate receipts

After the collaboration evidence and release criteria were merged, the Windows replay on clean checkout `53e64216c52e9c882ffbe3cf7955fe28b5990c0d` built 84 project modules from an empty project cache with the pinned Lean 4.36.0 dependencies. All 64 weight shards, the final type check, the axiom audit, and the independent 48-node Python replay passed. [Build receipt](post-merge-build.log) · [Type and axioms](axioms.log) · [Python output](post-merge-python.json)

The separate candidate Linux job at `12650d7` succeeded. The archived ZIP SHA-256 was `a62fd9c00702aee4d4e991186f09d671e67a2ac10a585df50bd00b0d9e21abd0`. The outer GitHub digest, inner manifest and compared raw log bytes matched. Lean build, audit and type-probe commands each recorded exit 0. [Candidate job](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47078529747/job/144156032247) · [Raw receipts](../../reports/shift-20261203-1515/candidate-lean/12650d7/BD04)
