#!/usr/bin/env bash
# Sourced by the hosted BD-02 workflow after graph and input literals have been compiled.
run tree-rejection timeout -k 15s 12m lean --threads=1 -s 65536 --run "$scripts/TreeReject.lean"
run tree-generate timeout -k 15s 10m python -B "$scripts/tree_generate.py" "$generated"
run tree-compile timeout -k 30s 3h python -B "$scripts/tree_compile.py" "$generated" "$out/tree"
