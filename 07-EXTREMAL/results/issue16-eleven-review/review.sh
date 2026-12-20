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
here=07-EXTREMAL/results/issue16-eleven-review
record compile g++ -std=c++17 -O3 "$here/seven_cut.cpp" -o cut
record prepare python -B "$here/cut.py" prepare
record screen ./cut evidence/tables.txt evidence/cut.tsv evidence/remaining.txt
record verify python -B "$here/cut.py" verify
cat evidence/verify.stdout
prev=07-EXTREMAL/results/issue16-four-remaining
record types python -B "$prev/high_ceiling.py" 07-EXTREMAL/results 14 40 11 evidence/types.txt
record build g++ -std=c++17 -O3 "$here/tight.cpp" -o orient
record sample ./orient 14 40 "$prev/extension-cores.txt" evidence/types.txt 0 96 2900
record audit python -B "$here/audit.py"
tail -1 evidence/audit.stdout
mkdir receipt
cp evidence/{head.txt,versions.txt,coverage.json,summary.json,*.exit.txt,*.command.txt} receipt/
(cd receipt && sha256sum * > SHA256SUMS)
