#!/usr/bin/env bash
set -eu
mkdir -p evidence
git rev-parse HEAD > evidence/head.txt
test "$(cat evidence/head.txt)" = "$GITHUB_SHA"
python -VV > evidence/python.txt
uname -a > evidence/system.txt
trap '(cd evidence && find . -type f ! -name SHA256SUMS -print0 | sort -z | xargs -0 sha256sum > SHA256SUMS)' EXIT
args=(python -B 07-EXTREMAL/results/issue16-one-cap14/census.py "$1")
printf '%q ' "${args[@]}" > evidence/check.command.txt
rc=0
"${args[@]}" > evidence/check.stdout 2> evidence/check.stderr || rc=$?
echo "$rc" > evidence/check.exit.txt
cat evidence/check.stderr >&2
exit "$rc"
