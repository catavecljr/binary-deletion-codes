# Lean 4 + Mathlib

The frozen toolchain is Lean 4.36.0 with Lake 5.0.0-src+611c117. Mathlib v4.36.0 is pinned at `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`.

## v1.0.0 original-file verification

[Released v1.0.0](https://github.com/catavecljr/binary-deletion-codes/releases/tag/v1.0.0) at `6d050627fb59495f339af65e9a364f4f48c4afb9` proves complete consumption of the original five byte trees (1,990,243, 75, 9,548, 48 and 2,668 bytes), the corresponding no-clique results, and the five unconditional optima (12, 6, 7, 6 and 7). The audited declarations use `propext`, `Classical.choice`, and `Quot.sound`.

The [unified Actions run](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47487583449) and [Windows receipts](https://github.com/catavecljr/binary-deletion-codes/releases/download/v1.0.0/windows-local-validation-v1.0.0.zip) record the results, including the original, malformed and legal-tag controls. The [release criteria](RELEASE-ACCEPTANCE.md) specify the input and proof bindings.

## Earlier research candidate

1. **Lean, five structured-certificate proofs.** At [candidate `9d44813`](https://github.com/catavecljr/binary-deletion-codes/commit/9d44813b46f8a043afc9858f045692a8ceb630f4), the kernel checked all five unconditional optimum theorems (12, 6, 7, 6, 7). The [type and axiom receipts](../reports/shift-20261203-1515/candidate-lean/9d44813) report only `propext`, `Classical.choice` and `Quot.sound`. See [the formalization source](source/Lean-Formalization).
2. **Python, five original byte streams.** The independent verifier regenerates the five graphs and replays the original on-disk proof trees. See [reproduction](../reproduce.py) and the [delivery receipts](../DELIVERY-STATUS.md).
3. **Lean, BD-04 original-file components.** [Component receipts](https://github.com/catavecljr/binary-deletion-codes/pull/4) cover input binding, decoding, coverage, graph/rank and degrees. The [full tree receipt](https://github.com/catavecljr/binary-deletion-codes/blob/91c88fba552ae7121fde5b394a99b3566918df62/reports/frozen-bd04/47158177434/combined-tree.log) shows that `NodeChunks.consumes` checked all 48 bytes after normalizing the representation at the root cutoff. On 4 December 2026 the [joint run](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47175183012) for the closed conclusion on those bytes was in progress. The [v1.0.0 release criteria](RELEASE-ACCEPTANCE.md) track original-file coverage for all five cases.

## Historical computation freeze

At tag [`v0.1.0`](https://github.com/catavecljr/binary-deletion-codes/releases/tag/v0.1.0), the environment restored for the compilation probe stopped at the Mathlib import because `Mathlib.olean` was missing. That historical probe counted zero kernel-checked unconditional optimum theorems. See its [build logs](build-logs) and the [earlier DC project](../03-VERIFIER/original/DC/lean).

## Restore the pinned source

Run from the public repository root with Python 3.12 or later.

```sh
python -B 05-LEAN/restore_sources.py ../lean-research
```

The script fetches the nine pinned upstream packages, verifies each against its recorded SHA-256 and places them in the fresh project's Lake directory. To use already downloaded archives, pass `--archives DIRECTORY`. The Lean toolchain itself is specified in `lean-toolchain`. Building or obtaining the compiled package dependencies is a separate step. See the [audit plan](DEPENDENCY-AUDIT-PLAN.md) and [next steps](NEXT-STEPS.md).

