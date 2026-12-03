# Independent check of the six candidate artifacts

All six original ZIPs match GitHub's per-artifact digests and sizes for candidate `9d44813b46f8a043afc9858f045692a8ceb630f4`. Each job succeeded. Across the six ZIPs, all 89 payloads match their corresponding SHA-256 manifests. The [machine-readable result](individual-receipts.json) records artifact IDs, individual digests, exact types and the checked input paths. [Hosted run](https://github.com/catavecljr/binary-deletion-codes/actions/runs/47084728435)

| Evidence | Independent check |
|---|---|
| Five Lean jobs | All five type drivers match the audited source and expected statement byte for byte. The names in the raw axiom output match the candidate's audit declarations. Every final theorem lists `propext`, `Classical.choice` and `Quot.sound`. All 41 archived files from BD-02 through BD-05 in prior evidence commit `8f35bc9` match the ZIP members exactly. |
| Frozen Python inputs and reports | Rehashed all 173 frozen Git blobs and compared the manifest with the entire frozen file list. Checked the five ball and tree hashes against their frozen bytes, and the five adjacency hashes and witness groups against the frozen case records. The hosted replay reports 1,990,243, 75, 9,548, 48 and 2,668 nodes in case order. The hosted pytest log reports five passes. |
| Revised paper and PDF | The manuscript matches the candidate Git blob. The six-page PDF and twelve other archived materials match the previous evidence. A fresh local text extraction from the actual PDF passed the candidate's checker for ten graph/tree digests, five appendices and the corrected attribution of weights to BD-02/04 and branching and colouring to BD-03/05. |

The local run used the original ZIPs, their run and job metadata, and Git objects. Lean compilation and the full Python tree replays are recorded by the hosted jobs. With `gh` authenticated and PyMuPDF installed, this command exits 0 from the repository root.

```sh
python -X utf8 -B reports/shift-20261203-1515/candidate-archive/9d44813/individual-receipts.py "../验证归档/9d44813/receipts"
```
