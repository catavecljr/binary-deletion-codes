#!/usr/bin/env bash
set -eu
folder=07-EXTREMAL/results/issue16-hall-orders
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
  prepare)
    record archive gh api repos/catavecljr/binary-deletion-codes/actions/artifacts/16707672200/zip
    mv evidence/archive.stdout source.zip
    record digest sha256sum source.zip
    record prepare python -B "$folder/orders.py" prepare
    ;;
  solve)
    check solver; check prep
    chmod +x solver/bin/*; cp solver/{programs.stdout,checker-head.stdout,cadical-version.stdout} evidence/
    record solve python -B "$folder/orders.py" solve "$2"
    mkdir report; cp evidence/{head.txt,decisions.json,solve.exit.txt} report/
    ;;
  finish)
    check prep
    record collect python -B "$folder/orders.py" collect
    ;;
  *) exit 2;;
esac
