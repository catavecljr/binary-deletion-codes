#!/usr/bin/env bash
set -eu
src=07-EXTREMAL/results/issue16-loss-five
mkdir -p evidence
git rev-parse HEAD > evidence/head.txt
test "$(cat evidence/head.txt)" = "$GITHUB_SHA"
trap '(cd evidence && find . -type f ! -path ./SHA256SUMS -print0 | sort -z | xargs -0 sha256sum > SHA256SUMS)' EXIT
record() {
    local name=$1 rc=0
    shift
    printf '%q ' "$@" >"evidence/$name.command.txt"
    printf '\n' >>"evidence/$name.command.txt"
    "$@" >"evidence/$name.stdout" 2>"evidence/$name.stderr" || rc=$?
    echo "$rc" >"evidence/$name.exit.txt"
    return "$rc"
}
record python python -V
record node node -v
record system uname -a
record graph python -B "$src/k135_graphs.py" --out evidence/graphs.jsonl
record embed python -B "$src/k135_embeddings.py" evidence/graphs.jsonl evidence/geometries.jsonl
record price node "$src/k135_price.mjs" evidence/geometries.jsonl
record totals python -B "$src/k135_counts.py" evidence
