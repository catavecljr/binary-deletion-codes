# Formalization progress

The release sequence starts with the computational research snapshot `v0.1.0`. The research checkpoints below record verification progress between releases.

| Case | Exact size | Current evidence | Scheduled release |
|---|---:|---|---|
| BD-01 | 12 | The kernel replay and final axiom audit passed in GitHub Actions at `a8583d35`. | `v0.2.0` |
| BD-02 | 6 | The unconditional Lean optimum theorem builds and its axiom audit passes. | `v0.3.0` |
| BD-03 | 7 | The independent Python replay passed. The final Lean theorem and axiom log are tracked in PR #1. | `v0.4.0` |
| BD-04 | 6 | The fresh Windows rerun built all 64 weight-check shards and passed the exact-theorem audit. Both independent Python replays checked 48 nodes. | `v0.5.0` |
| BD-05 | 7 | All 159 search groups and the unconditional Lean optimum theorem built locally. The final axiom audit passed. | `v0.6.0` |

All five computational certificates from `v0.1.0` replayed independently, including all 1,990,243 BD-01 proof-tree nodes. The four recorded final Lean audits list `propext`, `Classical.choice`, and `Quot.sound`. The case guides link the available logs and the [collaboration handoff](HANDOFF.md) lists the remaining release work.

- [BD-01 kernel replay](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47023554284)
- [BD-02 proof and audit](BD-02/README.md)
- [BD-04 proof and audit](BD-04/README.md)
- [BD-05 proof and audit](BD-05/README.md)
- [Independent BD-03 and BD-04 progress](https://github.com/catavecljr/binary-deletion-codes/pull/1)
- [Frozen v0.1.0 release](https://github.com/catavecljr/binary-deletion-codes/releases/tag/v0.1.0)
