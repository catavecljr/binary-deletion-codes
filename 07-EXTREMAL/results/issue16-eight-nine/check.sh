#!/usr/bin/env bash
set -eu
folder=07-EXTREMAL/results/issue16-eight-nine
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
  cover)
    g++ --version >> evidence/versions.txt
    record prep python -B "$folder/eight_nine.py" prepare "$2"
    record build g++ -O3 -std=c++17 -Wall -Wextra "$folder/embed.cpp" -o embed
    record binary sha256sum embed
    record embed ./embed evidence/cores.txt evidence/tables.txt first
    record qualify python -B "$folder/eight_nine.py" pack "$2"
    ;;
  solve)
    check solver; check prep
    chmod +x solver/bin/*; cp solver/{programs.stdout,checker-head.stdout,cadical-version.stdout} evidence/
    record solve python -B "$folder/eight_nine.py" solve "$2" "$3"
    mkdir brief; cp evidence/{head.txt,solve.exit.txt,decisions.json} brief/
    ;;
  collect)
    for dir in covers/*; do check "$dir"; done
    record collect python -B "$folder/eight_nine.py" collect
    ;;
  *) exit 2;;
esac
