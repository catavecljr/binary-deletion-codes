# Formalization progress

## Original-byte verification for v1.0.0

The [official v1.0.0 release](https://github.com/catavecljr/binary-deletion-codes/releases/tag/v1.0.0) records five completed original-file Lean proofs at `6d050627fb59495f339af65e9a364f4f48c4afb9`. The [unified Actions run](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47487583449) passed all required proof and packaging jobs. The [independent Windows receipts](https://github.com/catavecljr/binary-deletion-codes/releases/download/v1.0.0/windows-local-validation-v1.0.0.zip) record the local final proofs and controls.

On 5 December the hosted Lean 4.36.0 run at `9c90405e8a703c8b408bf8a44e1fc97a1d167ea1` closed BD-01. The kernel reports full consumption of 1,990,243 bytes, `NoBallClique 12 3 11`, and `maxCodeSize 12 3 = 12`. The three top modules exited 0. The audited declarations depend on `propext`, `Classical.choice`, and `Quot.sound`. The run reused 96 verified shards and 82 root joins. [Hosted close](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47481017264/job/145551713077) · [Original receipts](../reports/frozen-bd01/47481017264/bd01-frozen-exact.zip)

The fixed-candidate workflow builds all five cases, checks the rejection fixtures, renders the paper and collects evidence for the checked SHA. The owner tracks run IDs, individual failures and release status in [Issue #2](https://github.com/catavecljr/binary-deletion-codes/issues/2#issuecomment-7432022710).

## Earlier structured-certificate milestones

The release sequence starts with the computational research snapshot `v0.1.0`. The research checkpoints below record verification progress between releases.

| Case | Exact size | Current evidence | Scheduled release |
|---|---:|---|---|
| BD-01 | 12 | The kernel replay and final axiom audit passed in GitHub Actions at `a8583d35`. | `v0.2.0` |
| BD-02 | 6 | The unconditional Lean optimum theorem builds and its axiom audit passes. | `v0.3.0` |
| BD-03 | 7 | The Python replay and hosted Linux exact-theorem build passed, including the candidate type and axiom receipts at `12650d7`. | `v0.4.0` |
| BD-04 | 6 | Independent Windows and hosted Linux builds checked all 64 weight shards. Both Python replays checked 48 nodes. | `v0.5.0` |
| BD-05 | 7 | An independent clean Ubuntu build at `12650d7` checked 159 groups, 1,268 root branches, five root colours and the final theorem and axiom audit. | `v0.6.0` |

All five computational certificates from `v0.1.0` replayed independently, including all 1,990,243 BD-01 proof-tree nodes. The five individual Lean audits list `propext`, `Classical.choice`, and `Quot.sound`. The [collaboration handoff](HANDOFF.md) tracks the same-candidate receipts. The [release criteria](RELEASE-ACCEPTANCE.md) specify the completed kernel validation of the frozen bytes.

- [BD-01 kernel replay](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47023554284)
- [BD-02 proof and audit](BD-02/README.md)
- [BD-03 hosted audit](BD-03/README.md)
- [BD-04 independent Linux review](BD-04/DELIVERY.md)
- [BD-05 independent Linux build and axiom audit](BD-05/DELIVERY.md)
- [Independent BD-03 and BD-04 progress](https://github.com/catavecljr/binary-deletion-codes/pull/1)
- [Frozen v0.1.0 release](https://github.com/catavecljr/binary-deletion-codes/releases/tag/v0.1.0)
