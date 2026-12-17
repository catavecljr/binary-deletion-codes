#!/usr/bin/env bash
set -eu
mkdir evidence
git rev-parse HEAD > evidence/head.txt
test "$(cat evidence/head.txt)" = "$GITHUB_SHA"
{ python -V; g++ --version; uname -a; } > evidence/versions.txt
trap '(cd evidence && find . -type f ! -path ./SHA256SUMS -print0 | sort -z | xargs -0 sha256sum > SHA256SUMS)' EXIT
record() {
    local tag=$1 rc=0
    shift
    printf '%q ' "$@" > "evidence/$tag.command.txt"
    "$@" > "evidence/$tag.stdout" 2> "evidence/$tag.stderr" || rc=$?
    echo "$rc" > "evidence/$tag.exit.txt"
    tail -3 "evidence/$tag.stderr" >&2
    return "$rc"
}
here=07-EXTREMAL/results/issue16-seven-cut
record compile g++ -std=c++17 -O3 "$here/seven_cut.cpp" -o cut
record prepare python -B "$here/cut.py" prepare
record screen ./cut evidence/tables.txt evidence/cut.tsv evidence/remaining.txt
record verify python -B "$here/cut.py" verify
cat evidence/verify.stdout
mkdir brief
cp evidence/{head.txt,summary.json,*.exit.txt,remaining.txt,cut.tsv} brief/
(cd brief && sha256sum * > SHA256SUMS)
