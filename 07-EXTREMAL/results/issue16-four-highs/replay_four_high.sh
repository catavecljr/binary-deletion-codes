#!/usr/bin/env bash
set -eu
q=${1:?q}
shard=${2:?shard}
parts=${3:?number of shards}
cores=${4:?185-core file from the q12 sources step}
out=${5:-evidence/four-high-$q-$shard}
case "$q" in
    12) n=35 ;;
    14) n=40 ;;
    *) exit 2 ;;
esac
here=$(cd "$(dirname "$0")" && pwd)
results=07-EXTREMAL/results
mkdir -p "$out"
git rev-parse HEAD > "$out/head.txt"
if [[ -n "${GITHUB_SHA:-}" ]]; then test "$(cat "$out/head.txt")" = "$GITHUB_SHA"; fi
{ python --version; g++ --version; uname -a; } > "$out/versions.txt"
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
record compile g++ -std=c++17 -O2 -Wall -Wextra -pedantic -I"$results/issue16-four-middle" "$here/four_high_caps.cpp" -o "$out/four_high_caps"
record caps "$out/four_high_caps" "$q" "$n" "$cores" "$shard" "$parts"
record lengths python -B "$here/few_high.py" "$results" "$cores" "$q" 4 lengths "$out/lengths.txt" "$out/lengths.json" --sizes "$out/caps.stdout"
record rigid python -B "$here/few_high.py" "$results" "$cores" "$q" 4 rigid "$out/rigid.txt" "$out/rigid.json" --sizes "$out/lengths.txt"
record spectra python -B "$here/few_high.py" "$results" "$cores" "$q" 4 spectra "$out/spectra.txt" "$out/spectra.json" --sizes "$out/rigid.txt" --tables "$out/tables.txt"
record check python -B "$here/collect_four_high.py" shard "$q" "$parts" "$out" --shard "$shard"
