#!/usr/bin/env bash
# Invoke from 05-LEAN/source/Lean-Formalization on a GitHub-hosted runner.
set -euo pipefail
stage=${1:?expected basis, input, tree, graph-0..graph-7, or final}
case "$stage" in basis|input|tree|graph-[0-7]|final) ;; *) exit 2 ;; esac
: "${GITHUB_ACTIONS:?hosted runner required}" "${RUNNER_TEMP:?}" "${GITHUB_WORKSPACE:?}" "${GITHUB_SHA:?}"
project=$PWD
scripts="$GITHUB_WORKSPACE/05-LEAN/Frozen/BD02"
generated="$RUNNER_TEMP/generated"
out="$RUNNER_TEMP/receipts"
mkdir -p "$out"
head=$(git rev-parse HEAD)
printf 'stage=%s\ncheckout=%s\nGITHUB_SHA=%s\nrun_id=%s\nattempt=%s\n' \
  "$stage" "$head" "$GITHUB_SHA" "$GITHUB_RUN_ID" "$GITHUB_RUN_ATTEMPT" | tee "$out/identity.log"
[[ $head == "$GITHUB_SHA" ]]
export ELAN_TOOLCHAIN
ELAN_TOOLCHAIN=$(cat lean-toolchain)
export PYTHONDONTWRITEBYTECODE=1

source "$scripts/../hosted_receipt.sh"

compile() {
  local mod=$1
  run "$mod" timeout -k 15s 20m lean --threads=1 -s 65536 -o "$mod.olean" "$mod.lean"
}

objects() {
  find "$generated" -maxdepth 1 -type f \( -name '*.olean' -o -name '*.olean.*' -o -name '*.ir' \) \
    -printf '%f\n' | LC_ALL=C sort
}

run lean-version lean --version
run lake-version lake --version
run project-path lake env printenv LEAN_PATH
project_path=$(<"$out/project-path.log")
if [[ $stage == basis ]]; then
  run basis lake build BinaryDeletionFormalization.{FrozenCliqueBound,FrozenCoverage,FrozenIncidence,FrozenLayerChunks,FrozenDegree,Constructions,Maximum}
  run fixture lake env lean FrozenTreeTests.lean
  mkdir -p "$generated"
  export LEAN_PATH="$generated:$project_path"
  run inputs python -B "$scripts/input_proof.py" "$generated" "$out/bind" --stage bind
  run graph-generate python -B "$scripts/graph.py" "$generated"
  cd "$generated"
  while IFS= read -r mod; do compile "$mod"; done < graph-inputs.txt
  printf '%s\n' "$head" > "$generated/proof-source-head.txt"
  run package-seed tar -czf "$RUNNER_TEMP/seed.tar.gz" -C "$RUNNER_TEMP" generated -C "$project/.lake/build/lib" lean
  run checksum-seed sha256sum "$RUNNER_TEMP/seed.tar.gz"
  exit 0
fi

run extract-seed tar -xzf "$RUNNER_TEMP/seed.tar.gz" -C "$RUNNER_TEMP"
[[ $(<"$generated/proof-source-head.txt") == "$head" ]]
export LEAN_PATH="$generated:$RUNNER_TEMP/lean:$project_path"
cd "$generated"
objects > "$RUNNER_TEMP/before.txt"
case "$stage" in
  input)
    run coverage python -B "$scripts/input_proof.py" "$generated" "$out/input" --stage coverage
    ;;
  tree)
    source "$scripts/tree_stage.sh"
    ;;
  graph-*)
    shard=${stage#graph-}
    i=0
    while IFS= read -r mod; do
      if (( i % 8 == shard )); then compile "$mod"; fi
      i=$((i + 1))
    done < graph-blocks.txt
    ;;
  final)
    for part in input tree graph-{0..7}; do
      archive="$RUNNER_TEMP/parts/proof-$part.tar.gz"
      run "checksum-$part" sha256sum "$archive"
      run "extract-$part" tar -xzf "$archive" -C "$generated"
      [[ $(<"$generated/producer-$part.sha") == "$head" ]]
    done
    while IFS= read -r mod; do compile "$mod"; done < graph-final.txt
    run final timeout -k 15s 20m lean --threads=1 -s 65536 "$scripts/Final.lean"
    run final-audit python -B "$scripts/audit.py" "$out/final.log"
    exit 0
    ;;
esac

objects > "$RUNNER_TEMP/after.txt"
LC_ALL=C comm -13 "$RUNNER_TEMP/before.txt" "$RUNNER_TEMP/after.txt" > "$out/objects.txt"
[[ -s $out/objects.txt ]]
printf '%s\n' "$head" > "producer-$stage.sha"
archive="$RUNNER_TEMP/proof-$stage.tar.gz"
run package-proof tar -czf "$archive" -C "$generated" --verbatim-files-from -T "$out/objects.txt" "producer-$stage.sha"
run checksum-proof sha256sum "$archive"
