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

The first recorded poll found the Linux build running and the axiom step pending. [Timestamped poll](../../reports/shift-20261203-1515/bd03-pr3/job-before-audit.log) · [Hosted job](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47070661659/job/144128929700)
