# BD-05 · M₅(15) = 7

The target theorem is `BinaryDeletion.BD05.maxCodeSize_15_5`. It concerns correction of up to five arbitrary deletions. The explicit seven-word construction is in `BinaryDeletionFormalization.Constructions` and the matching upper bound is in `BinaryDeletionFormalization.BD05Exact`.

The upper bound routes every admissible word to a nonempty subset of its deletion ball. Disjoint deletion balls give disjoint, distinct representatives. The Lean proof excludes a packing of six representatives and adds the allowance of two for the constant outputs.

The covered-colour certificate retains all 1,268 original root branches in 159 groups. It divides large colour classes into smaller checks. Each checked row provides deletion outputs that belong to the row's representative and whose owner masks cover the class. `ResidualColourCover` proves that the original colour-checker predicate follows from that evidence. The search reuses the original branching theorem.

## Reproduction

Use Lean `4.36.0` and the exact dependencies in `05-LEAN/source/Lean-Formalization/.bootstrap/upstream-config/root-git-manifest.json`. The Mathlib commit is `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`. In a clean checkout, run:

```sh
cd 05-LEAN/source/Lean-Formalization
cp .bootstrap/upstream-config/root-lakefile.lean lakefile.lean
cp .bootstrap/upstream-config/root-git-manifest.json lake-manifest.json
lake exe cache get Mathlib.Data.Finset.Card Mathlib.Data.Finset.Image \
  Mathlib.Data.Finset.Lattice.Fold Mathlib.Data.Finset.Max \
  Mathlib.Data.Finset.Powerset Mathlib.Data.Fintype.Pi Mathlib.Data.List.OfFn
cd ../../..
python -B 05-LEAN/verify_case.py 5
python -B 03-VERIFIER/independent/audit.py --case 15 5
```

The Python checker reconstructs and replays the frozen tree of 2,668 nodes. The Lean checker uses its own generated colour certificate and search proof. The [regeneration commands](../Residual/README.md) reproduce the generated data.

On 3 December 2026, a Windows replay built all 159 search groups, the root colours and the exact theorem in Lean 4.36.0. The replay reused kernel-built model and incidence modules whose source bytes matched this checkout. The [final axiom log](axioms.log) confirms `maxCodeSize 15 5 = 7` and lists `propext`, `Classical.choice`, and `Quot.sound`.
