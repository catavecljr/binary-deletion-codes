#!/usr/bin/env bash
set -eu
here=07-EXTREMAL/results/issue16-four-certificates
mkdir -p evidence
git rev-parse HEAD > evidence/head.txt
test "$(cat evidence/head.txt)" = "$GITHUB_SHA"
{ python --version; uname -a; gh --version; } > evidence/versions.txt
trap '(cd evidence && find . -type f ! -path ./SHA256SUMS -print0 | sort -z | xargs -0 sha256sum > SHA256SUMS)' EXIT
record() {
    local name=$1 code=0
    shift
    printf '%q ' "$@" > "evidence/$name.command.txt"
    printf '\n' >> "evidence/$name.command.txt"
    "$@" > "evidence/$name.stdout" 2> "evidence/$name.stderr" || code=$?
    echo "$code" > "evidence/$name.exit.txt"
    cat "evidence/$name.stderr" >&2
    cat "evidence/$name.stdout"
    return "$code"
}
case "$1" in
    graph)
        record fetch python -B "$here/high7_evidence.py" fetch archives
        for ((graph=$2; graph<21; graph+=7)); do
            record "graph-$graph" python -B "$here/high7/h7_review.py" --ci archives --repo . --only-graph "$graph" --out "evidence/graph-$graph.jsonl"
        done
        ;;
    combine)
        record verify python -B "$here/high7_evidence.py" combine parts "$GITHUB_SHA"
        ;;
    *) exit 2 ;;
esac
