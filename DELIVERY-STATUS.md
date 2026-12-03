# Delivery status

The audited research candidate is [`9d44813b46f8a043afc9858f045692a8ceb630f4`](https://github.com/catavecljr/binary-deletion-codes/commit/9d44813b46f8a043afc9858f045692a8ceb630f4). Its paper, five optimum receipts, and reproduction tooling were integrated in [PR #1](https://github.com/catavecljr/binary-deletion-codes/pull/1). [PR #3](https://github.com/catavecljr/binary-deletion-codes/pull/3) adds an independent BD-03/BD-04 audit workflow. The original public computation snapshot uses the `v0.1.0` tag.

| Instance | Unconditional Lean optimum | Independently replayed frozen Python nodes |
| --- | --- | ---: |
| BD-01 | `maxCodeSize 12 3 = 12` | 1,990,243 |
| BD-02 | `maxCodeSize 12 4 = 6` | 75 |
| BD-03 | `maxCodeSize 13 4 = 7` | 9,548 |
| BD-04 | `maxCodeSize 14 5 = 6` | 48 |
| BD-05 | `maxCodeSize 15 5 = 7` | 2,668 |

The five types and raw axiom audits, the original 173-file freeze check, five Python verifier tests, the five byte-tree replays, and the unsigned six-page manuscript are in the same candidate run. The 1,194 archive payload hashes and the outer archive digest were checked independently. The final theorems use `propext`, `Classical.choice`, and `Quot.sound`. [Candidate CI](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47084728435) · [Reproduction and evidence index](reports/shift-20261203-1515/candidate-archive/9d44813/README.md)

The distribution tar.gz has SHA-256 `1ee3518772e11c06acd325ec76a5e401c0d3d4433cf1252bcc3446d90379d586`. Its manuscript PDF has SHA-256 `994cede3563e6d3a0575b6a0603113b55015b74f1611fb5ce41bbeb79e248e81`. [Archive](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47084728435/artifacts/15718502075) · [Editable manuscript](paper/manuscript.md)

## Frozen-byte release gate

The [v1.0.0 acceptance decision](05-LEAN/RELEASE-ACCEPTANCE.md) requires Lean kernel-checked full consumption and soundness on each of the five original byte files. [PR #4](https://github.com/catavecljr/binary-deletion-codes/pull/4) tracks the BD-04 exemplar. Exact binding, decoding and candidate coverage, the complete graph/rank check, general soundness, and 48/48 runtime consumption have receipts. Eight degree shards passed, while the combined degree theorem exceeded the prior memory cap. The true tree run reached the root cutoff boundary and failed on its representation equality. That same boundary now checks locally after normalization, with the original failure reproduced. The higher memory cap applies only to the combined degree theorem. [Degree jobs](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47137281223) · [Tree jobs](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47139504349) · [Follow-up commit](https://github.com/catavecljr/binary-deletion-codes/commit/8456b88f5c93d382d8b9f2a4af7b03d270b1e180)

The verified candidate covers the mathematical optima and the independent Python replay. The official v1.0.0 release is pending BD-04's combined kernel receipt, completion of the other four frozen-byte instances, and a final same-commit release audit. The literature assessment remains limited to sources examined and the paper leaves historical priority open.
