# BD-04 · M₅(14) = 6

Lean proves `BinaryDeletion.BD04.maxCodeSize_14_5` for correction of up to five arbitrary deletions. The six-word witness is in `BinaryDeletionFormalization.Constructions`. `BinaryDeletionFormalization.BD04Exact` checks the witness with the verified deletion-ball bitmask recurrence and proves the matching upper bound.

The integer certificate assigns weights to 166 length-nine outputs. Every length-14 word whose deletion ball avoids both constant outputs has score at least `10003`. Disjoint balls count each output's weight at most once. The total weight is `47900`, which is below `5 × 10003`, so at most four balls can avoid both constant outputs. At most one codeword can reach each constant output, giving the bound of six.

From the Lean project directory with the pinned dependencies installed, run the following.

```sh
lake build BinaryDeletionFormalization.BD04Exact
lake env lean BD04FinalAxiomAudit.lean
```

The [audit output](axioms.log) lists only `propext`, `Classical.choice`, and `Quot.sound` for the optimum theorem.

On 3 December 2026, the independent Windows recheck rebuilt all 64 BD-04 weight-check shards
and the exact theorem with Lean 4.36.0. The [frozen Python verifier](../../03-VERIFIER/independent/audit.py)
separately replayed 48 nodes. Its tree SHA-256 matches the collaborator's replay.
