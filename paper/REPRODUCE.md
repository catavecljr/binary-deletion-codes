# Reproduce the release candidate materials

The workflow `v1-frozen-candidate.yml` runs the five original-byte proofs, fixtures and materials on one commit. A push to `collab/v1-frozen-candidate` starts it. For an existing run, look up the ID in [Issue #2](https://github.com/catavecljr/binary-deletion-codes/issues/2#issuecomment-7432022710) and use `gh run rerun RUN_ID` to replay that revision. The top-level release package contains the source archive, raw receipts, PDF, file manifest and an evidence index with job and artifact IDs. Check the distributed ZIP against its accompanying `SHA256SUMS.txt`. After extracting it, run `sha256sum --check --strict FILES.sha256` from the extracted directory.

Download the `candidate-materials` artifact from the candidate run. Its `head.txt` records the full Git commit. The generated `manuscript.md`, `manuscript.tex`, `manuscript.pdf` and extracted `manuscript.txt` correspond to that checkout. The Markdown source for regeneration is `paper/manuscript.md`.

From the extracted artifact directory, run the following in Bash.

```bash
sha256sum --check --strict SHA256SUMS
export CANDIDATE_SHA=$(cat head.txt)
```

Use a clean Ubuntu 24.04 runner with Git, CPython 3.12 with venv, network access, and sudo for the PDF dependencies. Fetch the full repository history so Git can export the frozen commit. From the repository checkout, run the following.

```bash
git checkout --detach "$CANDIDATE_SHA"
out=$(mktemp -d)/candidate-materials
bash scripts/release/materials.sh "$out"
(cd "$out" && sha256sum --check --strict SHA256SUMS)
```

The script checks 173 hashes in the original freeze, compares the candidate's input files, runs five verifier unit tests and independently replays all five original trees. It generates the standalone TeX and PDF from Markdown with Pandoc and XeLaTeX. The PDF text check compares ten graph and tree hashes and all 38 codewords in the five witness appendices to the actual replay output. Section 9.1 identifies the proof methods and the scope of the earlier receipts.

Inspect `commands.log` for each command and numeric exit code. The corresponding `.stdout` and `.stderr` files contain the raw output. `replay.stdout` records the five cases, `pdf-info.stdout` the rendered page count, and `pdf-check.stdout` the numeric content checks. Tool versions and `SHA256SUMS` are in the same artifact. The per-case Lean jobs supply the kernel proof, theorem type, axioms and mutation receipts for the same candidate.
