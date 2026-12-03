# BD-02 · M₄(12) = 6

Lean proves `BinaryDeletion.BD02.maxCodeSize_12_4` for correction of up to four arbitrary deletions. The six-word construction is in `BinaryDeletionFormalization.Constructions`. The optimum theorem and its matching bounds are in `BinaryDeletionFormalization.BD02Exact`.

The upper bound uses an integer-weighted cover of the residual deletion balls. There are 76 single-output classes and 44 classes that accept balls containing at least two of three specified outputs. Two balls assigned to the same class share an output. The Lean kernel checks the score of every length-12 word that avoids both constant outputs. Each such ball has score at least `1000002`, and the class weights sum to `4955797`, which is less than `5 × 1000002`. A residual packing therefore has at most four balls. Each constant output can occur in at most one other codeword's ball.

The palette is the complete integer certificate. Replaying the proof does not require a linear-programming solver.

From the Lean project directory with the pinned dependencies installed, run the following.

```sh
lake build BinaryDeletionFormalization.BD02Exact
lake env lean BD02FinalAxiomAudit.lean
```

The [audit output](axioms.log) lists `propext`, `Classical.choice`, and `Quot.sound` for the exact optimum.
