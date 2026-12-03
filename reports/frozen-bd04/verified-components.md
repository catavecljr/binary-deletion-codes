# BD-04 hosted kernel results

| Component and source | Result |
| --- | --- |
| Mathematical bound, `f33b86c` | The bridge builds and its axiom audit exits 0. This resolves the earlier Boolean goal seen at `7e2cc70`. The theorem requires certified rank, degree, cell and tree premises. [Raw Lean output](47089839094/frozen-BD04-bound-1/axioms.log) |
| Incidence, `65b1772` | All 512 output columns on a 64-vertex block and one 9,438-bit row passed. The resulting pointwise edge theorem covers rank 0 against ranks 0–63. [Raw theorem](47091244114/frozen-BD04-incidence-1/soundness.log) |
| Coverage, `80a23c2` | All 256 word and 148 row shards compiled, followed by the combined membership theorem for the 16,384 words and 9,438 frozen rows. [Type and axioms](47089250269/frozen-BD04-coverage-full-1/coverage-shards/axioms.log) · [Individual command results](47089250269/frozen-BD04-coverage-full-1/full-coverage.log) |
| Graph and tree, `7e2cc70` | The separate graph sample passed. The direct kernel tree job ended with code 143 after compiling the graph literals. GitHub supplied runner diagnostics and no kernel artifact. [Graph sample](47086456951/frozen-BD04-graph-cert-1/graph-window.log) · [Runner excerpts](47086456951/failed-144183724231/runner-extract.log) |
| Input order, `f0e5f89` | The runner exited 143 after preparing the inputs and base project. The recorded output gives no Lean elaboration error. [Runner excerpts](47090791951/failed-144212381078/runner-extract.log) |

The full graph check at `bc2f33b` compiled 148 blocks, the generated shared inputs and the final combined module. All 150 commands exited 0. Both theorems use only the three standard axioms. [Raw types and axioms](47097790762/frozen-BD04-graph-full-1/graph-shards/FrozenBD04FullGraph.log) · [Hosted job and verified ZIP digest](47097790762/frozen-BD04-graph-full-1/receipt.json) · [Selected input identities at the subsequent PR head](retained-inputs-090a28b.log)

Each component directory contains the checked commit and job URL. For jobs with artifacts, the ZIP digest was verified against the Actions artifact metadata. For the two interrupted jobs the receipt records the hash of the complete runner log accompanying the excerpt.

At `090a28b` Actions completed the routing job and skipped the proof job. The preceding successful binding, decoder, strict order, coverage and graph receipts retain their individual checked SHAs. [Head check metadata](47099635683/skipped-144229804856/steps.json)

For `160b917` GitHub attributed the failing degrees job to loss of communication with the runner. The logs API returned HTTP 404 and the run has no degrees artifact. The last Lean command and its exit code cannot be determined from this evidence. At `7bc661c`, the tree runner recorded success for each non-root node, ending at node 47. Its step ended with exit 143 and a runner shutdown message. [Degree annotation](47098902622/failed-144227223061/annotations.json) · [Tree runner log](47098107926/failed-144224537779/runner.log) · [Generator and command logging fixtures](degree-tree-calibration-inputs.log)

## Degree and tree verification on the frozen data

| Checked SHA and job | Recorded result |
| --- | --- |
| `61856c9`, degree probes and first block | Rows 0, 4,719 and 9,437 each compiled. The first 32-row module exhausted Lean's memory limit and exited 134. [Probe log](47125087001/frozen-BD04-degrees-1/degree-sample.log) · [First block log](47125087001/frozen-BD04-degrees-1/degree-full.log) |
| `efebd1c`, degree calibration | Each of the 32 individual row proofs for ranks 0–31 exited 0. The same block that failed at `61856c9` then compiled in 0.85 s. The kernel printed `degreeBlock00000 : Span degreePredicate 0 32` and `[propext, Classical.choice, Quot.sound]`. [Original commands, type and axioms](47137281223/frozen-BD04-degrees-calibration-1/first-block.log) · [ZIP digest and job](47137281223/frozen-BD04-degrees-calibration-1/receipt.json) |
| `17d3039`, real root colouring | All 74 first-pass child blocks compiled. The pass module combining their proofs timed out at 720.05 s with exit 124. [Child exit codes](47124474292/frozen-BD04-layer-chunks-1/root-pass-0-blocks.tsv) · [Aggregate output](47124474292/frozen-BD04-layer-chunks-1/actual-FrozenLayerOrder0Pass0.log) |
| `0fa761b`, interval composition | The base Lean library and all three fixture colour passes compiled. The next fixture module expected `[3, 7]` for the two singleton intervals and exited 1. The job stopped at the fixture. [Commands and exits](47137392197/frozen-BD04-layer-chunks-1/commands.log) · [Lean diagnostic](47137392197/frozen-BD04-layer-chunks-1/fixture-FrozenLayerOrder0.log) |

The remaining degree blocks run in eight disjoint shards at `efebd1c`. Completion requires the full-span theorem and the raw `frozenDegrees` audit in `frozen-BD04-degrees-1`. At `1c5d6dc` the root order and cutoff of the three-node fixture both compiled. The first non-root colour module encountered a malformed tactic bullet, exited 1 and stopped before the real inputs. [38 successful modules and the first failure](47138499866/frozen-BD04-layer-chunks-1/module-status.tsv) · [Raw Lean error](47138499866/frozen-BD04-layer-chunks-1/fixture-FrozenLayerOrder1Pass0.log). The tree receipt must include success of `actual-FrozenNodeChunksBD04All` and its concrete `NodeChunks.consumes` output in `frozen-BD04-layer-chunks-1`. [Degree shards and assembly](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47137281223) · [Checked fixture job](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47138499866/job/144367365586)

At `efebd1c` the last two degree shards compiled 74 blocks covering 2,366 rows. Shard 6 covered [7072,8256) in 412 row windows and shard 7 covered [8256,9438) in 296. Every recorded row-window and block command exited 0. The first 32-row calibration and these two shards account for 2,398 distinct ranks. [Shard 6 commands and exits](47137281223/frozen-BD04-degrees-shard-6-1/shard.log) · [Shard 7 commands and exits](47137281223/frozen-BD04-degrees-shard-7-1/shard.log)

Git comparisons against `3631e39` returned 0 for the archived binaries and the listed source paths from the checked coverage, order, graph and degree commits. Each Lean receipt retains its own checked SHA. [Comparisons and exact file lists](retained-inputs-3631e39.log)
