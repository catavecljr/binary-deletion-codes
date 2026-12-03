# Lean 4 + Mathlib

The frozen toolchain is Lean 4.36.0 with Lake 5.0.0-src+611c117. Mathlib v4.36.0 is pinned at `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`.

- [Main project](source/Lean-Formalization) contains the shared definitions, five codebooks and drafted lower-bound proofs.
- [Earlier DC project](../03-VERIFIER/original/DC/lean) contains the increasing-position definitions and an axiom-audit entry point for three local lemmas.
- The compilation probe in the restored source environment failed at the Mathlib import because `Mathlib.olean` was missing. The frozen state has zero kernel-checked unconditional optimum theorems. [Build logs](build-logs)

## Restore the pinned source

Run from the public repository root with Python 3.12 or later.

```sh
python -B 05-LEAN/restore_sources.py ../lean-research
```

The script fetches the nine pinned upstream packages, verifies each against its recorded SHA-256 and places them in the fresh project's Lake directory. To use already downloaded archives, pass `--archives DIRECTORY`. The Lean toolchain itself is specified in `lean-toolchain`. Building or obtaining the compiled package dependencies is a separate step. See the [audit plan](DEPENDENCY-AUDIT-PLAN.md) and [next steps](NEXT-STEPS.md).

