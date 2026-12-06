#!/usr/bin/env bash
set -eu

results=07-EXTREMAL/results
here=$results/issue16-four-certificates/q12
out=${1:-evidence}
archives=${2:-archives}
mkdir -p "$out" "$archives"
git rev-parse HEAD > "$out/head.txt"
if [[ -n "${GITHUB_SHA:-}" ]]; then
    test "$(cat "$out/head.txt")" = "$GITHUB_SHA"
fi
{ python --version; g++ --version; gh --version; uname -a; } > "$out/versions.txt"
trap '(cd "$out" && find . -type f ! -path ./SHA256SUMS -print0 | sort -z | xargs -0 sha256sum > SHA256SUMS)' EXIT

record() {
    local label=$1 code=0
    shift
    printf '%q ' "$@" > "$out/$label.command.txt"
    printf '\n' >> "$out/$label.command.txt"
    "$@" > "$out/$label.stdout" 2> "$out/$label.stderr" || code=$?
    printf '%s\n' "$code" > "$out/$label.exit.txt"
    cat "$out/$label.stderr" >&2
    if [[ $label != caps ]]; then cat "$out/$label.stdout"; fi
    return "$code"
}

record historical python -B "$results/issue16-four-middle/frontier_inputs.py" "$results/issue16-small-triples" "$out/old.txt" "$out/old-index.jsonl"
record sources python -B "$here/inputs.py" "$archives" "$out/old.txt" "$out/cores.txt"
record two python -B "$here/enumerate_q12.py" two "$out/cores.txt" "$out/two-open.txt" "$out/two.json"
record compile g++ -std=c++17 -O2 -Wall -Wextra -pedantic "$here/three_high_caps.cpp" -o "$out/three_high_caps"
record caps "$out/three_high_caps" 12 35
record lengths python -B "$here/enumerate_q12.py" lengths "$out/cores.txt" "$out/fifteen.txt" "$out/lengths.json" --sizes "$out/caps.stdout"
record spectra python -B "$here/enumerate_q12.py" spectra "$out/cores.txt" "$out/seven.txt" "$out/spectra.json" --sizes "$out/fifteen.txt" --tables "$out/nine.txt"
record traces python -B "$here/high_traces.py" "$out/nine.txt" "$out/traces.json" "$out/five.txt"
