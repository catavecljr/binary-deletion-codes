# Formalization progress

The release sequence starts with the computational research snapshot `v0.1.0`. The research checkpoints below record verification progress between releases.

| Case | Exact size | Current evidence | Scheduled release |
|---|---:|---|---|
| BD-01 | 12 | The full Lean graph model builds. Search certificate groups are replaying in GitHub Actions. | `v0.2.0` |
| BD-02 | 6 | The unconditional Lean optimum theorem builds and its axiom audit passes. | `v0.3.0` |
| BD-03 | 7 | The residual model and certificate checker build. The generated proof groups are replaying. | `v0.4.0` |
| BD-04 | 6 | The unconditional Lean optimum theorem builds and its axiom audit passes. | `v0.5.0` |
| BD-05 | 7 | The residue model and packed owner-table checker build. The generated proof groups are replaying. | `v0.6.0` |

All five computational certificates from `v0.1.0` replayed independently, including all 1,990,243 BD-01 proof-tree nodes. The BD-02 and BD-04 exact theorems use `propext`, `Classical.choice`, and `Quot.sound`. Their audit logs are alongside the case guides.

- [BD-01 kernel replay](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47023554284)
- [BD-02 proof and audit](BD-02/README.md)
- [BD-04 proof and audit](BD-04/README.md)
- [Frozen v0.1.0 release](https://github.com/catavecljr/binary-deletion-codes/releases/tag/v0.1.0)
