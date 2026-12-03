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
