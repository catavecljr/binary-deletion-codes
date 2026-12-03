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
run tree-build lake build BinaryDeletionFormalization.FrozenTree
run tree-fixtures lake env lean FrozenTreeTests.lean
