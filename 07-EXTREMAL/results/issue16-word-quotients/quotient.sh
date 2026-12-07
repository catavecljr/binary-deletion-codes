#!/usr/bin/env bash
set -eu
folder=07-EXTREMAL/results/issue16-word-quotients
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
    check solver
    chmod +x solver/bin/*; cp solver/{checker-head.stdout,cadical-version.stdout,programs.stdout} evidence/
    record selftest python -B "$folder/quotients.py" selftest
    record plan python -B "$folder/quotients.py" plan
    echo "cases=$(cat evidence/plan.stdout)" >> "$GITHUB_OUTPUT"
    ;;
  solve)
    check solver; check inputs
    chmod +x solver/bin/*; cp solver/{checker-head.stdout,cadical-version.stdout,programs.stdout} evidence/
    record decision python -B "$folder/quotients.py" solve "$2"
    mkdir brief; cp evidence/{head.txt,result.json,decision.exit.txt} brief/
    ;;
  summary)
    check inputs
    for dir in briefs/*; do test "$(cat "$dir/head.txt")" = "$GITHUB_SHA"; test "$(cat "$dir/decision.exit.txt")" = 0; done
    record summary python -B "$folder/quotients.py" summary
    cp inputs/{selftest.stdout,selftest.exit.txt,plan.json} evidence/
    ;;
  *) exit 2;;
esac
