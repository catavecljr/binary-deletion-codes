#!/usr/bin/env bash
set -eu
d=07-EXTREMAL/results/issue16-four-one-high
mkdir -p evidence
git rev-parse HEAD > evidence/head.txt
test "$(cat evidence/head.txt)" = "$GITHUB_SHA"
{ python -V; uname -a; } > evidence/versions.txt
trap '(cd evidence && find . -type f ! -path ./SHA256SUMS -print0 | sort -z | xargs -0 sha256sum > SHA256SUMS)' EXIT
mode=$1
shift
if [[ "$mode" = probe || "$mode" = full ]]; then
    (cd solver && sha256sum --quiet -c SHA256SUMS)
    test "$(cat solver/head.txt)" = "$GITHUB_SHA"
    chmod +x solver/bin/*
    cp solver/{programs.stdout,cadical-version.stdout,checker-head.stdout} evidence/
fi
args=(python -I -B "$d/q21_order_cases.py" "$mode" "$@")
printf '%q ' "${args[@]}" > evidence/command.txt
printf '\n' >> evidence/command.txt
rc=0
"${args[@]}" >evidence/output.json 2>evidence/stderr.txt || rc=$?
echo "$rc" > evidence/exit.txt
cat evidence/stderr.txt >&2
test "$rc" = 0
if [[ "$mode" = plan || "$mode" = filter ]]; then
    echo "cases=$(cat evidence/output.json)" >> "$GITHUB_OUTPUT"
fi
