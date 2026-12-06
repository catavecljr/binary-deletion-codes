#!/usr/bin/env bash
set -eu
mkdir -p evidence
git rev-parse HEAD > evidence/head.txt
test "$(cat evidence/head.txt)" = "$GITHUB_SHA"
{ python --version; uname -a; } > evidence/versions.txt
trap '(cd evidence && find . -type f ! -path ./SHA256SUMS -print0 | sort -z | xargs -0 sha256sum > SHA256SUMS)' EXIT
if [[ $1 != classify ]]; then
    (cd solver && sha256sum --quiet -c SHA256SUMS)
    test "$(cat solver/head.txt)" = "$GITHUB_SHA"
    chmod +x solver/bin/*
    cp solver/{checker-head.stdout,programs.stdout,cadical-version.stdout} evidence/
fi
args=(python -B 07-EXTREMAL/results/issue16-four-certificates/replay.py "$@")
printf '%q ' "${args[@]}" > evidence/verify.command.txt
printf '\n' >> evidence/verify.command.txt
rc=0; "${args[@]}" > evidence/verify.stdout 2> evidence/verify.stderr || rc=$?
echo "$rc" > evidence/verify.exit.txt
cat evidence/verify.stderr >&2
cat evidence/verify.stdout
exit "$rc"
