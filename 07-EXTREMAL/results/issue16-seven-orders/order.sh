#!/usr/bin/env bash
set -eu
folder=07-EXTREMAL/results/issue16-seven-orders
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

case "$1" in
  plan)
    g++ --version >> evidence/versions.txt
    record archive gh api repos/catavecljr/binary-deletion-codes/actions/artifacts/16005956296/zip
    mv evidence/archive.stdout source.zip
    record content sha256sum source.zip
    record prepare python -B "$folder/seven.py" prepare
    record build g++ -O3 -std=c++17 -Wall -Wextra 07-EXTREMAL/results/issue16-eight-nine/embed.cpp -o embed
    record embed ./embed evidence/cores.txt evidence/tables.txt first
    record qualify python -B "$folder/seven.py" qualify
    ;;
  orders)
    check prep; check solver; chmod +x solver/bin/*
    cp solver/{programs.stdout,cadical-version.stdout,checker-head.stdout} evidence/
    record solve python -B "$folder/seven.py" orders "$2"
    mkdir brief; cp evidence/{head.txt,solve.exit.txt,decisions.json} brief/
    ;;
  collect)
    check prep
    record collect python -B "$folder/seven.py" collect
    ;;
  *) exit 2;;
esac
