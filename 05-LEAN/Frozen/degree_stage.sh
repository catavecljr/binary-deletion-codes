#!/usr/bin/env bash
# Each job starts from its own checkout of GITHUB_SHA within the same Actions run.
set -euo pipefail
export LEAN_NUM_THREADS=2
stage=${1:?calibrate, shard or assemble}
out="$RUNNER_TEMP/degree-receipt"
parts="$RUNNER_TEMP/degree-parts"
shared="$RUNNER_TEMP/degree-inputs"
generated="$RUNNER_TEMP/bd04-final"
scripts="$GITHUB_WORKSPACE/05-LEAN/Frozen"
mkdir -p "$out" "$parts" "$shared" "$generated"
source "$scripts/hosted_receipt.sh"
cd "$GITHUB_WORKSPACE/05-LEAN/source/Lean-Formalization"
run head git rev-parse HEAD
run candidate test "$(git rev-parse HEAD)" = "$GITHUB_SHA"
run version lean --version
run basis lake build BinaryDeletionFormalization.FrozenCoverage BinaryDeletionFormalization.FrozenDegree
export ELAN_TOOLCHAIN="$(cat lean-toolchain)"
project_path=$(lake env printenv LEAN_PATH)
export LEAN_PATH="$generated:$project_path"
cd "$generated"

if [[ $stage == calibrate ]]; then
  run graph-source python -B "$scripts/generate_graph_certificate.py" "$generated" --inputs-only
  run graph-literals lean --threads=1 -o FrozenBD04GraphInputs.olean FrozenBD04GraphInputs.lean
  cp FrozenBD04OrderedRows.bin FrozenBD04GraphInputs.lean FrozenBD04GraphInputs.olean* "$shared/"
  printf '%s\n' "$GITHUB_SHA" > "$shared/candidate"
  cp "$out/version.log" "$shared/lean-version.txt"
  (cd "$shared" && sha256sum candidate lean-version.txt FrozenBD04OrderedRows.bin FrozenBD04GraphInputs.* > SHA256SUMS)
  run first-block python -B "$scripts/check_degrees.py" "$generated" --mode calibrate --bundle "$parts"
else
  (cd "$shared" && run shared-hashes sha256sum --check --strict SHA256SUMS)
  run shared-candidate cmp "$shared/candidate" "$out/head.log"
  run shared-toolchain cmp "$shared/lean-version.txt" "$out/version.log"
  cp "$shared"/FrozenBD04GraphInputs.* "$shared/FrozenBD04OrderedRows.bin" "$generated/"
  case "$stage" in
    shard)
      run shard python -B "$scripts/check_degrees.py" "$generated" --mode shard --shard "${2:?index}" --shards 8 --bundle "$parts"
      ;;
    assemble)
      for artifact in "$RUNNER_TEMP"/downloaded-degree-parts/bd04-degree-part-*; do
        ln -s "$artifact" "$parts/${artifact##*bd04-degree-part-}"
      done
      run assemble python -B "$scripts/check_degrees.py" "$generated" --mode assemble --shards 8 --bundle "$parts"
      ;;
    *) exit 2 ;;
  esac
fi
