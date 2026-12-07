#!/usr/bin/env bash
set -eu
d=07-EXTREMAL/results/issue16-fewer-highs
mkdir evidence
git rev-parse HEAD > evidence/head.txt
test "$(cat evidence/head.txt)" = "$GITHUB_SHA"
{ python -V; g++ --version; uname -a; } > evidence/versions.txt
trap '(cd evidence && find . -type f ! -name SHA256SUMS -print0 | sort -z | xargs -0 sha256sum > SHA256SUMS)' EXIT
record() {
    local tag=$1 rc=0
    shift
    printf '%q ' "$@" > "evidence/$tag.command.txt"; printf '\n' >> "evidence/$tag.command.txt"
    "$@" > "evidence/$tag.stdout" 2> "evidence/$tag.stderr" || rc=$?
    echo "$rc" > "evidence/$tag.exit.txt"
    return "$rc"
}
case "$1" in
  plan)
    record plan python -B "$d/single_private.py" plan
    echo "parts=$(cat evidence/plan.stdout)" >> "$GITHUB_OUTPUT"
    ;;
  private)
    record prep python -B "$d/single_private.py" prepare "$2"
    record build g++ -O3 -std=c++17 -Wall -Wextra -pedantic "$d/private_menu.cpp" -o private-menu
    record binary sha256sum private-menu
    record search ./private-menu evidence/cuts.txt evidence/queries.txt 30000
    record decide python -B "$d/single_private.py" finish "$2"
    ;;
  summary)
    record summary python -B "$d/single_summary.py"
    ;;
esac
