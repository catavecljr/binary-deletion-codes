#!/usr/bin/env bash
# Sourced by check.sh after the component checks pass.
scripts="$GITHUB_WORKSPACE/05-LEAN/Frozen"
source "$scripts/hosted_receipt.sh"
generated="$RUNNER_TEMP/bd04-final"
run basis lake build BinaryDeletionFormalization.FrozenBound BinaryDeletionFormalization.FrozenCoverage BinaryDeletionFormalization.FrozenIncidence BinaryDeletionFormalization.FrozenLayerChunks BinaryDeletionFormalization.FrozenDegree
project_path=$(lake env printenv LEAN_PATH)
export ELAN_TOOLCHAIN="$(cat lean-toolchain)"
export LEAN_PATH="$generated:$project_path"
run inputs python -B "$scripts/bind_bd04.py" "$generated"
run routes python -B "$scripts/generate_coverage.py" "$generated"
run membership python -B "$scripts/check_coverage_shards.py" "$generated" "$out/coverage-shards" --workers 2
run decode-order python -B "$scripts/check_input_order.py" "$generated"
run graph-inputs python -B "$scripts/generate_graph_certificate.py" "$generated" --inputs-only
cd "$generated"
run graph-literals lean --threads=1 -o FrozenBD04GraphInputs.olean FrozenBD04GraphInputs.lean
run graph python -B "$scripts/check_full_graph.py" "$generated" "$out/graph-shards"
run degrees python -B "$scripts/check_degrees.py" "$generated" --mode full
run colour-source python -B "$scripts/generate_layer_chunks.py" "$generated" --mode all --slice 64
while IFS= read -r mod; do
  run "$mod" timeout -k 15s 12m lean --threads=1 -s 65536 -o "$mod.olean" "$mod.lean"
done < layer-modules.txt
run final lean --threads=1 "$scripts/FrozenBD04ExactReplay.lean"
run final-axioms python -B "$scripts/check_final_axioms.py" "$out/final.log"
