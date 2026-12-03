# Reproduce the candidate evidence

Use the commit in the artifact's `head.txt` or in the assembled distribution's `CANDIDATE_COMMIT`. The candidate workflow uses the PR head, so a GitHub pull-request test merge and its branch head may have different IDs. An earlier green run for the same theorem remains a separate historical receipt.

## Frozen Python computation and paper

On a clean Ubuntu 24.04 hosted runner with Git history (including `13f2aa36b5cafde4ed13be43c37e7df21061eb8e`), Python 3.12, `venv`, network access and passwordless sudo, run from the repository root:

~~~bash
git checkout --detach "$CANDIDATE_SHA"
bash scripts/release/materials.sh "$RUNNER_TEMP/candidate-materials"
~~~

The script checks that the candidate's frozen manifest, witness list and certificate inputs match the freeze commit, verifies all 173 manifest entries in an isolated export of that commit, and runs the five verifier tests. A single independent Python invocation then checks all five frozen byte trees. It regenerates candidate deletion balls, checks the witness and graph, checks the archived hashes, and consumes the complete preorder stream. The JSON receipt includes the parameters, optimum, vertex/edge counts, node count, and digest for each tree. The paper check compares its appendix witnesses, five table rows, graph/tree fingerprints and stated optima to this output.

The candidate manuscript is `paper/manuscript.md`. The reviewed tables and bibliography are under `04-LITERATURE/`; the computational snapshot's earlier manuscript is retained under `03-VERIFIER/original/DC/paper/`. Pandoc uses the single-backslash math extension and pdfLaTeX. The artifact contains the exact source and PDF, tool versions, PDF metadata, command lines, exit codes, stdout and stderr. `SOURCE_DATE_EPOCH` comes from the checked commit. Numerically unchanged results can have different replay times or tool versions on another run.

## Lean evidence

The hosted candidate workflow separately checks five Lean theorems. Its jobs build theorem-specific structured certificates and audit the final declarations. BD-02 and BD-04 use integer weights on deletion outputs to bound disjoint packings. BD-03 and BD-05 use branching and colouring certificates for the residual graph. The corresponding source entries are `BinaryDeletion.BD02.noClique` in `BD02Exact.lean`, `BinaryDeletion.BD04.noClique` in `BD04Exact.lean`, `BinaryDeletion.BD03.packingBound` in `BD03Search.lean`, and `BinaryDeletion.BD05.packingBound` in `BD05Search.lean`. The five candidate-BD artifacts contain the tested SHA, build and audit commands, output and file digests. Review the theorem types against the five rows of the paper, along with the raw `#print axioms` output. The audit permits `propext`, `Classical.choice` and `Quot.sound`.

The Python JSON establishes a replay of the exact archived byte trees. A Lean proof about structured data establishes the optimum expressed by its type. The release decision accepts the structured proof and the matching Python replay for each of v0.4.0 and v0.5.0. For v1.0.0, all five original byte streams must additionally have a kernel-checked, input-bound replay deriving the no-clique result. The maintainer accepts a direct decoder or a verified conversion. [Release decision](https://github.com/catavecljr/binary-deletion-codes/blob/53e64216c52e9c882ffbe3cf7955fe28b5990c0d/05-LEAN/RELEASE-ACCEPTANCE.md)

## Verify or rebuild the distribution

Download the completed run's `reviewed-inputs-<SHA>` artifact. Inside its download directory:

~~~bash
sha256sum --check --strict SHA256SUMS
mkdir extracted
tar -xzf "candidate-$CANDIDATE_SHA.tar.gz" -C extracted
(cd extracted && test "$(cat CANDIDATE_COMMIT)" = "$CANDIDATE_SHA" && sha256sum --check --strict --quiet FILES.sha256)
~~~

The tar member `source/` is a Git export of that SHA. All six evidence directories come from the same successful workflow run. Each has its own manifest and `head.txt`. `FILES.sha256` lists the source and evidence payload, with the enclosing archive's digest outside the archive. To reconstruct the same archive from those receipts, download the six named artifacts into separate directories and run in the same clean Ubuntu checkout:

~~~bash
bash scripts/release/bundle.sh "$RUNNER_TEMP/receipts" "$RUNNER_TEMP/distribution"
~~~

The bundler normalizes archive timestamps, member order, owner and group for fixed inputs. New workflow runs intentionally produce new receipts and can change the final digest. Publishing any reviewed archive, tagging the commit and assigning a release number are maintainer actions.
