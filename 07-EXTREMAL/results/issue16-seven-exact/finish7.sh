#!/usr/bin/env bash
set -eu
folder=07-EXTREMAL/results/issue16-seven-exact
middle=07-EXTREMAL/results/issue16-four-middle
mkdir evidence
git rev-parse HEAD > evidence/head.txt
test "$(cat evidence/head.txt)" = "$GITHUB_SHA"
{ python -V; gh --version; g++ --version; uname -a; } > evidence/versions.txt
trap '(cd evidence && find . -type f ! -path ./SHA256SUMS -print0 | sort -z | xargs -0 sha256sum > SHA256SUMS)' EXIT
record(){
    local n=$1 rc=0
    shift
    printf '%q ' "$@" > "evidence/$n.command.txt"
    "$@" > "evidence/$n.stdout" 2> "evidence/$n.stderr" || rc=$?
    echo "$rc" > "evidence/$n.exit.txt"
    tail -20 "evidence/$n.stderr" >&2
    return "$rc"
}
case "$1" in
    census)
        record old python -B "$middle/frontier_inputs.py" 07-EXTREMAL/results/issue16-small-triples evidence/old.txt evidence/old.jsonl
        record compile g++ -O2 -std=c++17 "$middle/join_fast.cpp" -o join
        record enumerate ./join 7 21 evidence/old.txt 2400
        gzip -c evidence/enumerate.stdout > evidence/tables.txt.gz
        ;;
    rerun)
        for f in solver prep; do
            (cd "$f" && sha256sum --quiet -c SHA256SUMS)
            test "$(cat "$f/head.txt")" = "$GITHUB_SHA"
        done
        chmod +x solver/bin/*
        cp solver/{programs.stdout,checker-head.stdout,cadical-version.stdout} evidence/
        ;;
    total) for d in parts/*; do (cd "$d" && sha256sum --quiet -c SHA256SUMS); done ;;
esac
record audit python -B "$folder/audit7.py" "$@"
tail -2 evidence/audit.stdout
