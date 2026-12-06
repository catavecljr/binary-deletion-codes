#!/usr/bin/env bash
set -eu
dir=07-EXTREMAL/results/issue16-three
mkdir -p evidence/search
git rev-parse HEAD > evidence/head.txt
test "$(cat evidence/head.txt)" = "${GITHUB_SHA:-$(git rev-parse HEAD)}"
{ python --version; g++ --version; node --version; uname -a; } > evidence/versions.txt
trap '(cd evidence && find . -type f ! -name SHA256SUMS -print0 | sort -z | xargs -0 sha256sum > SHA256SUMS)' EXIT
record() {
    local name=$1 rc=0
    shift
    printf '%q ' "$@" > "evidence/$name.command.txt"
    printf '\n' >> "evidence/$name.command.txt"
    "$@" > "evidence/$name.stdout" 2> "evidence/$name.stderr" || rc=$?
    echo "$rc" > "evidence/$name.exit.txt"
    cat "evidence/$name.stderr" >&2
    return "$rc"
}
record rays node "$dir/core_rays.mjs" 2 evidence/rays
record burnside python -B "$dir/check_counts.py"
record compile g++ -std=c++17 -O3 -Wall -Wextra -pedantic 07-EXTREMAL/results/issue16/endpoint_search.cpp -o /tmp/issue16-search
record partition awk -v "p=$PART" '(NR-1)%4==p' evidence/rays/q9-cores.txt
record solve python -B "$dir/q9_search.py" --solver /tmp/issue16-search --cores evidence/partition.stdout --out evidence/search --budget 100000 --probe-count 64 --plain-count 1 --plain-budget 1000000
record verify python -B "$dir/q9_search.py" --verify --cores evidence/partition.stdout --out evidence/search
cat evidence/verify.stdout
if grep -q '"status":"SAT"' evidence/search/coverage.jsonl; then
    record witness python -B "$dir/expand_witness.py" evidence/rays/rays.jsonl evidence/search/coverage.jsonl 1
    cat evidence/witness.stdout
fi
