#!/usr/bin/env bash
set -eu
dir=07-EXTREMAL/results/issue16-uniform
mkdir -p evidence tools
git rev-parse HEAD > evidence/head.txt
test "$(cat evidence/head.txt)" = "$GITHUB_SHA"
{ python --version; g++ --version; uname -a; zstd --version; } > evidence/versions.txt
trap '(cd evidence && find . -type f ! -path ./SHA256SUMS -print0 | sort -z | xargs -0 sha256sum > SHA256SUMS)' EXIT
record() {
    local name=$1 rc=0
    shift
    printf '%q ' "$@" > "evidence/$name.command.txt"
    printf '\n' >> "evidence/$name.command.txt"
    "$@" > "evidence/$name.stdout" 2> "evidence/$name.stderr" || rc=$?
    echo "$rc" > "evidence/$name.exit.txt"
    cat "evidence/$name.stderr" >&2
    cat "evidence/$name.stdout"
    return "$rc"
}
record build-writer g++ -std=c++17 -O3 -Wall -Wextra -pedantic "$dir/materialize_fan.cpp" -o tools/materialize
record build-reader g++ -std=c++17 -O3 -Wall -Wextra -pedantic "$dir/check_fan_words.cpp" -o tools/check-words
record small-plan python -B "$dir/fan_plan.py" evidence/small.txt --smoke
record small-write tools/materialize evidence/small.txt small.bin
record small-read tools/check-words small.bin evidence/small-pairs.tsv
record integer-plan python -B "$dir/fan_plan.py" evidence/k216-plan.txt
record full-write tools/materialize evidence/k216-plan.txt k216.bin
record full-read tools/check-words k216.bin evidence/k216-pairs.tsv
record size-and-optimum python -B -c 'import json, math, os; r=json.load(open("evidence/full-read.stdout")); k,q,n=r["k"],r["q"],r["n"]; assert (k,q,n,r["pairs"])==(216,11594656,552125,23220); assert n==(8*q+16*math.comb(k,3))//k; assert os.path.getsize("k216.bin")==16+4*k*n; print(r)'
record raw-digest sha256sum k216.bin
record compress zstd -q -T2 -5 k216.bin -o evidence/k216.bin.zst
record compressed-integrity zstd -t evidence/k216.bin.zst
