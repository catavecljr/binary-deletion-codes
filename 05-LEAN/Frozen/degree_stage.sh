#!/usr/bin/env bash
# Always check the current GITHUB_SHA. An assembly-only run may import the pinned producer.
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
  assembly_args=()
  if [[ ${BD04_DEGREE_PRODUCER_RUN:-$GITHUB_RUN_ID} != "$GITHUB_RUN_ID" ]]; then
    # This producer built all 295 blocks and uploaded their manifests before its join failed.
    run producer-run test "$BD04_DEGREE_PRODUCER_RUN" = 47137281223
    run producer-stage test "$stage" = assemble
    run producer-objects gh api "repos/$GITHUB_REPOSITORY/actions/runs/$BD04_DEGREE_PRODUCER_RUN/artifacts?per_page=100"
    run producer-identities jq --exit-status --slurpfile index \
      "$GITHUB_WORKSPACE/reports/frozen-bd04/47137281223/object-artifact-index.json" '
        def identity: [.id, .name, .size_in_bytes, .digest, .workflow_run.head_sha];
        ([.artifacts[] | select(.name | startswith("bd04-degree-")) |
          select(.expired == false) | identity] | sort) ==
        ([$index[0][] | identity] | sort)' "$out/producer-objects.log"
    producer=efebd1c368d9913309a861a5ca4aa26df6379a98
    run shared-candidate test "$(cat "$shared/candidate")" = "$producer"
    project=05-LEAN/source/Lean-Formalization
    # These are the recursive in-repository Lean imports of FrozenDegree and FrozenCoverage.
    (cd "$GITHUB_WORKSPACE" && run producer-sources git diff --exit-code "$producer" "$GITHUB_SHA" -- \
      "$project"/{lean-toolchain,.bootstrap/upstream-config} \
      "$project"/BinaryDeletionFormalization/{BD01Data,BD01Model,BallDP,BallTable,BitMasks,CliqueSearch,CliqueSplit,Definitions,EdgeTable,FrozenBalls,FrozenCoverage,FrozenDegree,FrozenGraph,FrozenGraphCertificate,NatTable,OwnerTable,PackedBallTable,RankTable,Reduction,ResidualModel,WordTable}.lean)
    run regenerate-graph python -B "$scripts/generate_graph_certificate.py" "$RUNNER_TEMP/current-graph" --inputs-only
    run graph-source-match cmp "$RUNNER_TEMP/current-graph/FrozenBD04GraphInputs.lean" "$shared/FrozenBD04GraphInputs.lean"
    run graph-bytes-match cmp "$RUNNER_TEMP/current-graph/FrozenBD04OrderedRows.bin" "$shared/FrozenBD04OrderedRows.bin"
    assembly_args=(--proof-head "$producer")
  else
    run shared-candidate cmp "$shared/candidate" "$out/head.log"
  fi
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
      run assemble python -B "$scripts/check_degrees.py" "$generated" --mode assemble --shards 8 --bundle "$parts" "${assembly_args[@]}"
      ;;
    *) exit 2 ;;
  esac
fi
