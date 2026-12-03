# Residual deletion-ball certificates

BD-03 and BD-05 retain a nonempty representative mask inside each admissible deletion ball. The kernel verifies the route for every input word and checks that routing preserves the size of a disjoint family. The certificate checker then rules out a residual packing of six masks.

The output-to-vertex masks are checked by transposing 64-by-64 bit rectangles in Lean. The six permutation stages each have kernel-verified index semantics. An equality in every rectangle, with the owner-mask range checks, certifies the whole incidence relation used by the search checker.

The generated Lean modules are included in the case source. They can be reconstructed from the repository root using Python 3.12 or later. Pass `3` or `5` for the desired case.

```sh
python -B 05-LEAN/Residual/generate_residual.py 3 --repository .
python -B 05-LEAN/Residual/generate_transpose.py 05-LEAN/source/Lean-Formalization/BinaryDeletionFormalization/Transpose64Data.lean
python -B 05-LEAN/Residual/generate_owner_grid.py --case 3 --repository .
```

The generated `Validity` modules import the grid-based owner checks. These certify the owner relation used in the search proofs without replaying each owner as a separate traversal of the full table.
