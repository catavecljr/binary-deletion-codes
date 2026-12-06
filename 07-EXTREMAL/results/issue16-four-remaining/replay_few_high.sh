#!/usr/bin/env bash
set -eu

q=${1:?expected 14 or 18}
case "$q" in
    14) n=40 ;;
    18) n=50 ;;
    *) echo "expected 14 or 18" >&2; exit 2 ;;
esac
out=${2:-evidence/few-high-$q}
archives=${3:-archives}
results=07-EXTREMAL/results
here=$(cd "$(dirname "$0")" && pwd)
prior=$results/issue16-four-certificates/q12
mkdir -p "$out" "$archives"
git rev-parse HEAD > "$out/head.txt"
if [[ -n "${GITHUB_SHA:-}" ]]; then test "$(cat "$out/head.txt")" = "$GITHUB_SHA"; fi
{ python --version; g++ --version; gh --version; uname -a; } > "$out/versions.txt"
trap '(cd "$out" && find . -type f ! -path ./SHA256SUMS -print0 | sort -z | xargs -0 sha256sum > SHA256SUMS)' EXIT
record() {
    local tag=$1 code=0
    shift
    printf '%q ' "$@" > "$out/$tag.command.txt"
    printf '\n' >> "$out/$tag.command.txt"
    "$@" > "$out/$tag.stdout" 2> "$out/$tag.stderr" || code=$?
    printf '%s\n' "$code" > "$out/$tag.exit.txt"
    cat "$out/$tag.stderr" >&2
    if [[ $tag != caps ]]; then cat "$out/$tag.stdout"; fi
    return "$code"
}
audit() {
    local h=$1 mode=$2 step=$3
    shift 3
    record "$q-$step" python -B "$here/few_high.py" "$results" "$out/cores.txt" "$q" "$h" "$mode" "$out/$q-$step.txt" "$out/$q-$step.json" "$@"
}
record historical python -B "$results/issue16-four-middle/frontier_inputs.py" "$results/issue16-small-triples" "$out/old.txt" "$out/old-index.jsonl"
record sources python -B "$prior/inputs.py" "$archives" "$out/old.txt" "$out/cores.txt"
record compile g++ -std=c++17 -O2 -Wall -Wextra -pedantic "$prior/three_high_caps.cpp" -o "$out/three_high_caps"
record caps "$out/three_high_caps" "$q" "$n"
audit 1 rigid one
audit 2 lengths two
audit 2 rigid two-rigid --sizes "$out/$q-two.txt"
audit 2 spectra two-exact --sizes "$out/$q-two-rigid.txt" --tables "$out/$q-two-tables.txt"
audit 3 lengths three --sizes "$out/caps.stdout"
audit 3 rigid three-rigid --sizes "$out/$q-three.txt"
audit 3 spectra three-exact --sizes "$out/$q-three-rigid.txt" --tables "$out/$q-three-tables.txt"
record check python -B "$here/check_few_high.py" "$results" "$out" "$q"
