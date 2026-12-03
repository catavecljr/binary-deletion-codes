#!/usr/bin/env bash
# Sourced by check.sh after it has selected the project and opened the raw log directory.
set -euo pipefail
source "$GITHUB_WORKSPACE/05-LEAN/Frozen/hosted_receipt.sh"
scripts="$GITHUB_WORKSPACE/05-LEAN/Frozen"
generated="$RUNNER_TEMP/bd04-layer-chunks"
fixture="$RUNNER_TEMP/bd04-layer-fixture"
project_path=$(lake env printenv LEAN_PATH)
export ELAN_TOOLCHAIN="$(cat lean-toolchain)"
run basis lake build BinaryDeletionFormalization.FrozenLayerChunks
run generate-fixture python -B "$scripts/generate_layer_chunks.py" "$fixture" --fixture --mode all --slice 2 --root-slice 1 --block-slices 2
compile_modules () {
  local folder=$1 label=$2 mod
  export LEAN_PATH="$folder:$project_path"
  while IFS= read -r mod; do
    printf "begin %s %s\n" "$label" "$mod"
    run "$label-$mod" /usr/bin/time -f 'elapsed_seconds=%e max_rss_kb=%M' timeout -k 15s 12m lean --threads=1 -s 65536 -o "$mod.olean" "$mod.lean" || return $?
  done < "$folder/layer-modules.txt"
}
cd "$fixture"
compile_modules "$fixture" fixture
run inputs python -B "$scripts/bind_bd04.py" "$generated"
run graph-inputs python -B "$scripts/generate_graph_certificate.py" "$generated" --inputs-only
cd "$generated"
export LEAN_PATH="$generated:$project_path"
run literals lean --threads=1 -o FrozenBD04GraphInputs.olean FrozenBD04GraphInputs.lean
run generate-real python -B "$scripts/generate_layer_chunks.py" "$generated" --mode all --slice 64
run save-stop-boundary cp FrozenLayerStop0Boundary.lean layer-modules.txt "$out/"
compile_modules "$generated" actual
