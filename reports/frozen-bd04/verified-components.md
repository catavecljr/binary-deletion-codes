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
