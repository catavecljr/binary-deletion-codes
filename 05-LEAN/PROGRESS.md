# Formalization progress

The release sequence starts with the computational research snapshot `v0.1.0`. The research checkpoints below record verification progress between releases.

| Case | Exact size | Current evidence | Scheduled release |
|---|---:|---|---|
| BD-01 | 12 | The kernel replay and final axiom audit passed in GitHub Actions at `a8583d35`. | `v0.2.0` |
| BD-02 | 6 | The unconditional Lean optimum theorem builds and its axiom audit passes. | `v0.3.0` |
| BD-03 | 7 | The Python replay and hosted Linux exact-theorem build passed, including the candidate type and axiom receipts at `12650d7`. | `v0.4.0` |
| BD-04 | 6 | Independent Windows and hosted Linux builds checked all 64 weight shards. Both Python replays checked 48 nodes. | `v0.5.0` |
| BD-05 | 7 | An independent clean Ubuntu build at `12650d7` checked 159 groups, 1,268 root branches, five root colours and the final theorem and axiom audit. | `v0.6.0` |

All five computational certificates from `v0.1.0` replayed independently, including all 1,990,243 BD-01 proof-tree nodes. The five individual Lean audits list `propext`, `Classical.choice`, and `Quot.sound`. The [collaboration handoff](HANDOFF.md) tracks the same-candidate receipts. The [release criteria](RELEASE-ACCEPTANCE.md) specify the remaining kernel validation of the frozen bytes.

- [BD-01 kernel replay](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47023554284)
- [BD-02 proof and audit](BD-02/README.md)
- [BD-03 hosted audit](BD-03/README.md)
- [BD-04 independent Linux review](BD-04/DELIVERY.md)
- [BD-05 independent Linux build and axiom audit](BD-05/DELIVERY.md)
- [Independent BD-03 and BD-04 progress](https://github.com/catavecljr/binary-deletion-codes/pull/1)
- [Frozen v0.1.0 release](https://github.com/catavecljr/binary-deletion-codes/releases/tag/v0.1.0)
