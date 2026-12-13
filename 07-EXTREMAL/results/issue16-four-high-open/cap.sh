#!/usr/bin/env bash
set -eu
folder=07-EXTREMAL/results/issue16-four-high-open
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
  witnesses)
    record witnesses python -B "$folder/cap_verify.py" witnesses
    ;;
  proof)
    check solver; chmod +x solver/bin/*
    cp solver/{checker-head.stdout,cadical-version.stdout,programs.stdout} evidence/
    record proof python -B "$folder/cap_verify.py" proof "$2"
    ;;
  one-cap)
    check solver; chmod +x solver/bin/*
    cp solver/{checker-head.stdout,cadical-version.stdout,programs.stdout} evidence/
    record primary python -B 07-EXTREMAL/results/issue16-one-cap14/audit.py
    ;;
  summary)
    check one
    test "$(cat one/primary.exit.txt)" = 0
    cp one/{tables.txt,one-cap.json,replay.stdout,replay.exit.txt} evidence/
    check words
    for dir in parts/*; do check "$dir"; done
    record summary python -B "$folder/cap_summary.py"
    cp words/witnesses.json "$folder/physical.json" 07-EXTREMAL/M4-FOUR-CAPPED.md evidence/
    ;;
  *) exit 2;;
esac
