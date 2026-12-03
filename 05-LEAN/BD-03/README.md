# BD-03 · M₄(13) = 7

A length-13 binary code correcting four deletions can contain seven words. The Lean declaration `BinaryDeletion.BD03.maxCodeSize_13_4` states the matching upper bound as an equality. It uses a seven-word witness and a proof excluding six pairwise disjoint residual deletion balls. [Theorem source](../source/Lean-Formalization/BinaryDeletionFormalization/BD03Exact.lean) · [Project source audit](../../reports/shift-20261203-1515/proof-source-audit.md)

## Frozen Python certificate

The independent Python verifier rebuilt the residual graph (6,006 vertices and 2,207,322 edges), checked the witness and replayed all 9,548 nodes of the frozen no-clique tree. The command below exited 0 on `931a6b1a9a9f72f2ac3d7bb6c066ec48b400f4cb`. The Lean proof checks its own structured certificates. [Python replay log](../../reports/shift-20261203-1515/python-certificates.log) · [Frozen proof-tree metadata](../../03-VERIFIER/original/DC/certificate/proof_tree_13_4.json)

```sh
python -B 03-VERIFIER/independent/audit.py --case 13 4
```

## Linux build and final audit

The independent PR #3 job uses the following commands in `05-LEAN/source/Lean-Formalization`. Its audit input queries the axioms of four declarations. An additional `#check BinaryDeletion.BD03.maxCodeSize_13_4` on the delivery source is needed to record Lean's inferred type. [PR #3 audit input](https://github.com/catavecljr/binary-deletion-codes/blob/e600f7414d9520f6ba5720daf53ccf398845d3dd/05-LEAN/source/Lean-Formalization/BD03FinalAxiomAudit.lean)

```sh
lake build BinaryDeletionFormalization.BD03Exact
lake env lean BD03FinalAxiomAudit.lean
```

At 17:31 Beijing time on 3 December 2026, the job completed successfully with Lean 4.36.0. Lean printed four axiom reports. Each of `lowerBound`, `noClique`, `exactOptimum` and `maxCodeSize_13_4` depends only on `propext`, `Classical.choice` and `Quot.sound`. The two commands above and the Python axiom validator exited 0, as established by the successful Bash steps with `-e -o pipefail`. The job did not print numeric exit codes or the theorem type. [Build output](../../reports/shift-20261203-1515/bd03-pr3/build.log) · [Raw axiom output](../../reports/shift-20261203-1515/bd03-pr3/axioms.log) · [Job record](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47070661659/job/144128929700)

The job checked out test merge `e600f7414d9520f6ba5720daf53ccf398845d3dd` (PR head `e98a8f6`). Its entire Lean project directory has the same tree ID as PR #1 commit `732812b09f76a863953085f00a31fa0383edd52f`. Original artifact `lean-BD03-1` had ZIP SHA-256 `52e004f907ab569de789f956e226681e6e37bba8eadc0b043c856fcb62cd6cd3`; the two archived files preserve the uncompressed bytes. [Source comparison, hashes and exit evidence](../../reports/shift-20261203-1515/bd03-pr3/verification.log) · [Original artifact](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47070661659/artifacts/15702964056)
