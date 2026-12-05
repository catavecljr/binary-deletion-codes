# Delivery status

## Released v1.0.0

[Download v1.0.0](https://github.com/catavecljr/binary-deletion-codes/releases/tag/v1.0.0). The release tag points to the jointly verified commit `6d050627fb59495f339af65e9a364f4f48c4afb9`. All five original-byte Lean cases, the independent Python replay, the paper and the distribution passed in [the same Actions run](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47487583449). The release includes the same tested source tree, the revised PDF and 120 original receipts. The distribution ZIP has SHA-256 `74c59113d09cdf4439f2747b27c3f533d19854f3854cf46d4cc87d4d30ba7543`.

The [Windows verification receipts](https://github.com/catavecljr/binary-deletion-codes/releases/download/v1.0.0/windows-local-validation-v1.0.0.zip) record a local Lean 4.36.0 run of the final proofs and controls, the five Python tests and full replay. See the [release acceptance record](https://github.com/catavecljr/binary-deletion-codes/pull/7#issuecomment-7443057565) and the [Lean evidence summary](05-LEAN/LEAN-STATUS.md).

## Earlier audited candidate

The revised paper is available as [PDF](paper/manuscript.pdf) and [editable source](paper/manuscript.md). See the [review notes](paper/REVIEW-NOTES.md) and [reproduction entry point](reproduce.py). The published reproduction bundle has [Zenodo version DOI `10.5281/zenodo.24794763`](https://doi.org/10.5281/zenodo.24794763). The original 9d44813 evidence is retained below.

The audited research candidate is [`9d44813b46f8a043afc9858f045692a8ceb630f4`](https://github.com/catavecljr/binary-deletion-codes/commit/9d44813b46f8a043afc9858f045692a8ceb630f4). Its paper, five optimum receipts, and reproduction tooling were integrated in [PR #1](https://github.com/catavecljr/binary-deletion-codes/pull/1). [PR #3](https://github.com/catavecljr/binary-deletion-codes/pull/3) adds an independent BD-03/BD-04 audit workflow. The original public computation snapshot uses the `v0.1.0` tag.

| Instance | Unconditional Lean optimum | Independently replayed frozen Python nodes |
| --- | --- | ---: |
| BD-01 | `maxCodeSize 12 3 = 12` | 1,990,243 |
| BD-02 | `maxCodeSize 12 4 = 6` | 75 |
| BD-03 | `maxCodeSize 13 4 = 7` | 9,548 |
| BD-04 | `maxCodeSize 14 5 = 6` | 48 |
| BD-05 | `maxCodeSize 15 5 = 7` | 2,668 |

The five types and raw axiom audits, the original 173-file freeze check, five Python verifier tests, the five byte-tree replays, and the original candidate manuscript are in the same candidate run. The 1,194 archive payload hashes and the outer archive digest were checked independently. The final theorems use `propext`, `Classical.choice`, and `Quot.sound`. [Candidate CI](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47084728435) · [Reproduction and evidence index](reports/shift-20261203-1515/candidate-archive/9d44813/README.md)

The distribution tar.gz has SHA-256 `1ee3518772e11c06acd325ec76a5e401c0d3d4433cf1252bcc3446d90379d586`. Its manuscript PDF has SHA-256 `994cede3563e6d3a0575b6a0603113b55015b74f1611fb5ce41bbeb79e248e81`. [Archive](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47084728435/artifacts/15718502075) · [Editable manuscript](paper/manuscript.md)

## Historical BD-04 checkpoint

BD-04 has a [kernel receipt for consuming the original 48 bytes](https://github.com/catavecljr/binary-deletion-codes/blob/91c88fba552ae7121fde5b394a99b3566918df62/reports/frozen-bd04/47158177434/combined-tree.log). The [evidence summary](05-LEAN/LEAN-STATUS.md) distinguishes the structured-certificate proofs, independent byte replay and the BD-04 components. On 4 December 2026 the [joint run](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47175183012) for the closed no-clique theorem on the original BD-04 bytes was still in progress. This was an intermediate checkpoint before all five cases passed the [release acceptance criteria](05-LEAN/RELEASE-ACCEPTANCE.md).
