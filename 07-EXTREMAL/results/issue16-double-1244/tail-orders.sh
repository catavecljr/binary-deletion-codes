#!/usr/bin/env bash
set -eu
folder=07-EXTREMAL/results/issue16-double-1244
mkdir -p evidence
git rev-parse HEAD > evidence/head.txt
test "$(cat evidence/head.txt)" = "$GITHUB_SHA"
{ python -V; uname -a; } > evidence/versions.txt
manifest() { (cd "$1" && find . -type f ! -path ./SHA256SUMS -print0 | sort -z | xargs -0 sha256sum > SHA256SUMS); }
check() { (cd "$1" && sha256sum --quiet -c SHA256SUMS); test "$(cat "$1/head.txt")" = "$GITHUB_SHA"; }
trap 'manifest evidence' EXIT
record() {
    local n=$1 rc=0
    shift
    printf '%q ' "$@" > "evidence/$n.command.txt"; printf '\n' >> "evidence/$n.command.txt"
    "$@" > "evidence/$n.stdout" 2> "evidence/$n.stderr" || rc=$?
    echo "$rc" > "evidence/$n.exit.txt"; cat "evidence/$n.stderr" >&2; return "$rc"
}
if [[ "$1" == solve ]]; then
    check solver
    chmod +x solver/bin/*
    cp solver/{checker-head.stdout,programs.stdout,cadical-version.stdout} evidence/
fi
record "$1" python -B "$folder/tail_orders.py" "$@"
if [[ "$1" == plan ]]; then echo "parts=$(cat evidence/plan.stdout)" >> "$GITHUB_OUTPUT"; fi
if [[ "$1" == solve ]]; then mkdir brief; cp evidence/{head.txt,solve.exit.txt,result.json} brief/; fi
