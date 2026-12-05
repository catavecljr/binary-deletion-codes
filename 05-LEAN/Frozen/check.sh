#!/usr/bin/env bash
set -euo pipefail
out=$(realpath -m "${1:?output directory}")
mkdir -p "$out"
run() {
  local label=$1 rc=0
  shift
  printf '%q ' "$@" >> "$out/commands.log"
  printf '\n' >> "$out/commands.log"
  "$@" >"$out/$label.log" 2>&1 || rc=$?
  printf 'exit=%s log=%s.log\n' "$rc" "$label" | tee -a "$out/commands.log"
  if (( rc != 0 )); then tail -n 30 "$out/$label.log"; fi
  return "$rc"
}
cd 05-LEAN/source/Lean-Formalization
run head git rev-parse HEAD
run version lean --version
case "${2:?component}" in
  input) run input-binding python -B "$GITHUB_WORKSPACE/05-LEAN/Frozen/bind_bd04.py" "$RUNNER_TEMP/bd04-inputs" ;;
  replay)
    run input-binding python -B "$GITHUB_WORKSPACE/05-LEAN/Frozen/bind_bd04.py" "$RUNNER_TEMP/bd04-inputs"
    run prepare lake build BinaryDeletionFormalization.FrozenGraph BinaryDeletionFormalization.FrozenBalls BinaryDeletionFormalization.FrozenTree
    project_path=$(lake env printenv LEAN_PATH)
    run full-replay env "LEAN_PATH=$RUNNER_TEMP/bd04-inputs:$project_path" lean --run FrozenBD04Run.lean
    ;;
  kernel|graph-cert)
    generated="$RUNNER_TEMP/bd04-inputs"
    run inputs python -B "$GITHUB_WORKSPACE/05-LEAN/Frozen/bind_bd04.py" "$generated"
    run graph-inputs python -B "$GITHUB_WORKSPACE/05-LEAN/Frozen/generate_graph_certificate.py" "$generated" --inputs-only
    if [[ $2 == kernel ]]; then
      run basis lake build BinaryDeletionFormalization.FrozenTree
    else
      run basis lake build BinaryDeletionFormalization.FrozenGraphCertificate
      run graph-fixtures lake env lean FrozenGraphCertificateTests.lean
    fi
    project_path=$(lake env printenv LEAN_PATH)
    export LEAN_PATH="$generated:$project_path"
    export ELAN_TOOLCHAIN="$(cat lean-toolchain)"
    driver="$PWD/FrozenBD04KernelReplay.lean"
    cd "$generated"
    run graph-literals lean -o FrozenBD04GraphInputs.olean FrozenBD04GraphInputs.lean
    if [[ $2 == kernel ]]; then
      run kernel-replay timeout -k 20s 20m lean -s 131072 "$driver"
    else
      run graph-window-source python -B "$GITHUB_WORKSPACE/05-LEAN/Frozen/generate_graph_certificate.py" "$generated" --skip-inputs --first-row 0 --rows 1 --columns 64
      run graph-window lean FrozenBD04GraphWindow_0_1_64.lean
    fi
    ;;
  incidence)
    generated="$RUNNER_TEMP/bd04-inputs"
    run inputs python -B "$GITHUB_WORKSPACE/05-LEAN/Frozen/bind_bd04.py" "$generated"
    run basis lake build BinaryDeletionFormalization.FrozenIncidence
    run fixtures lake env lean FrozenIncidenceTests.lean
    run graph-inputs python -B "$GITHUB_WORKSPACE/05-LEAN/Frozen/generate_graph_certificate.py" "$generated" --inputs-only
    run sample python -B "$GITHUB_WORKSPACE/05-LEAN/Frozen/generate_incidence_sample.py" "$generated" --first 0 --row 0
    project_path=$(lake env printenv LEAN_PATH)
    export LEAN_PATH="$generated:$project_path"
    export ELAN_TOOLCHAIN="$(cat lean-toolchain)"
    cd "$generated"
    run graph-literals lean -o FrozenBD04GraphInputs.olean FrozenBD04GraphInputs.lean
    for component in Inputs Block Row; do
      module="FrozenIncidenceSample$component"
      run "sample-$component" /usr/bin/time -f 'elapsed_seconds=%e max_rss_kb=%M' timeout -k 15s 12m lean -s 131072 -o "$module.olean" "$module.lean"
    done
    run soundness lean FrozenIncidenceSample.lean
    ;;
  input-order)
    generated="$RUNNER_TEMP/bd04-inputs"
    run inputs python -B "$GITHUB_WORKSPACE/05-LEAN/Frozen/bind_bd04.py" "$generated"
    run basis lake build BinaryDeletionFormalization.FrozenCoverage
    export ELAN_TOOLCHAIN="$(cat lean-toolchain)"
    export LEAN_PATH="$(lake env printenv LEAN_PATH)"
    run order-decode timeout -k 20s 25m python -B "$GITHUB_WORKSPACE/05-LEAN/Frozen/check_input_order.py" "$generated"
    ;;
  graph-full)
    generated="$RUNNER_TEMP/bd04-inputs"
    run inputs python -B "$GITHUB_WORKSPACE/05-LEAN/Frozen/bind_bd04.py" "$generated"
    run basis lake build BinaryDeletionFormalization.FrozenIncidence
    export ELAN_TOOLCHAIN="$(cat lean-toolchain)"
    project_path=$(lake env printenv LEAN_PATH)
    export LEAN_PATH="$generated:$project_path"
    checker="$GITHUB_WORKSPACE/05-LEAN/Frozen/check_full_graph.py"
    run fixture python -B "$checker" "$RUNNER_TEMP/graph-fixture" "$out/fixture-shards" --fixture
    run graph-inputs python -B "$GITHUB_WORKSPACE/05-LEAN/Frozen/generate_graph_certificate.py" "$generated" --inputs-only
    cd "$generated"
    run graph-literals lean -o FrozenBD04GraphInputs.olean FrozenBD04GraphInputs.lean
    run full-graph python -B "$checker" "$generated" "$out/graph-shards"
    ;;
  nodes)
    generated="$RUNNER_TEMP/bd04-inputs"
    run inputs python -B "$GITHUB_WORKSPACE/05-LEAN/Frozen/bind_bd04.py" "$generated"
    run basis lake build BinaryDeletionFormalization.FrozenNodeChunks
    project_path=$(lake env printenv LEAN_PATH)
    run fixture-source python -B "$GITHUB_WORKSPACE/05-LEAN/Frozen/FrozenNodeChunks.py" "$generated" --fixture
    run fixture lake env lean "$generated/FrozenNodeChunksFixtureAll.lean"
    run graph-inputs python -B "$GITHUB_WORKSPACE/05-LEAN/Frozen/generate_graph_certificate.py" "$generated" --inputs-only
    export LEAN_PATH="$generated:$project_path"
    export ELAN_TOOLCHAIN="$(cat lean-toolchain)"
    cd "$generated"
    run literals lean -o FrozenBD04GraphInputs.olean FrozenBD04GraphInputs.lean
    run leaf-source python -B "$GITHUB_WORKSPACE/05-LEAN/Frozen/FrozenNodeChunks.py" "$generated" --mode leaf
    run leaf timeout -k 15s 10m lean -s 131072 FrozenNodeChunksBD04Leaf.lean
    run root-source python -B "$GITHUB_WORKSPACE/05-LEAN/Frozen/FrozenNodeChunks.py" "$generated" --mode root-order
    run root-order timeout -k 15s 15m lean -s 131072 FrozenNodeChunksBD04RootOrder.lean
    ;;
  layer-chunks)
    source "$GITHUB_WORKSPACE/05-LEAN/Frozen/check_layer_chunks.sh"
    ;;
  degrees)
    source "$GITHUB_WORKSPACE/05-LEAN/Frozen/hosted_receipt.sh"
    generated="$RUNNER_TEMP/bd04-degrees"
    run inputs python -B "$GITHUB_WORKSPACE/05-LEAN/Frozen/bind_bd04.py" "$generated"
    run basis lake build BinaryDeletionFormalization.FrozenCoverage BinaryDeletionFormalization.FrozenDegree
    run graph-inputs python -B "$GITHUB_WORKSPACE/05-LEAN/Frozen/generate_graph_certificate.py" "$generated" --inputs-only
    export ELAN_TOOLCHAIN="$(cat lean-toolchain)"
    project_path=$(lake env printenv LEAN_PATH)
    export LEAN_PATH="$generated:$project_path"
    cd "$generated"
    run literals lean --threads=1 -o FrozenBD04GraphInputs.olean FrozenBD04GraphInputs.lean
    run degree-sample timeout -k 15s 10m python -B "$GITHUB_WORKSPACE/05-LEAN/Frozen/check_degrees.py" "$generated" --mode sample
    run degree-full python -B "$GITHUB_WORKSPACE/05-LEAN/Frozen/check_degrees.py" "$generated" --mode full
    ;;
  final-replay)
    source "$GITHUB_WORKSPACE/05-LEAN/Frozen/check_final_replay.sh"
    ;;
  coverage-full)
    generated="$RUNNER_TEMP/bd04-inputs"
    run inputs python -B "$GITHUB_WORKSPACE/05-LEAN/Frozen/bind_bd04.py" "$generated"
    run generate python -B "$GITHUB_WORKSPACE/05-LEAN/Frozen/generate_coverage.py" "$generated"
    run basis lake build BinaryDeletionFormalization.FrozenCoverage
    export ELAN_TOOLCHAIN="$(cat lean-toolchain)"
    export LEAN_PATH="$(lake env printenv LEAN_PATH)"
    run full-coverage python -B "$GITHUB_WORKSPACE/05-LEAN/Frozen/check_coverage_shards.py" "$generated" "$out/coverage-shards" --workers 2
    ;;
  calibration)
    generated="$RUNNER_TEMP/bd04-inputs"
    run inputs python -B "$GITHUB_WORKSPACE/05-LEAN/Frozen/bind_bd04.py" "$generated"
    run generate python -B "$GITHUB_WORKSPACE/05-LEAN/Frozen/generate_coverage.py" "$generated" --calibration
    run basis lake build BinaryDeletionFormalization.FrozenCoverage
    project_path=$(lake env printenv LEAN_PATH)
    export LEAN_PATH="$generated:$project_path"
    export ELAN_TOOLCHAIN="$(cat lean-toolchain)"
    cd "$generated"
    run routes lean -o FrozenBD04Routes.olean FrozenBD04Routes.lean
    run words lean FrozenBD04Word00112.lean
    run masks lean FrozenBD04Row00000.lean
    ;;
  bound)
    run bridge lake build BinaryDeletionFormalization.FrozenBound
    run axioms lake env lean FrozenBoundAudit.lean
    ;;
  tree|balls|graph|coverage)
    module="Frozen${2^}"
    run build lake build "BinaryDeletionFormalization.$module"
    run fixtures lake env lean "${module}Tests.lean"
    ;;
  *) exit 2 ;;
esac
