#!/usr/bin/env bash
set -eu
mkdir -p evidence
git rev-parse HEAD > evidence/head.txt
test "$(cat evidence/head.txt)" = "$GITHUB_SHA"
python -VV > evidence/python.txt
uname -a > evidence/system.txt
trap '(cd evidence && find . -type f ! -name SHA256SUMS -print0 | sort -z | xargs -0 sha256sum > SHA256SUMS)' EXIT
if [[ $1 == solve ]]; then
    (cd solver && sha256sum --quiet -c SHA256SUMS)
    (cd prep && sha256sum --quiet -c SHA256SUMS)
    test "$(cat solver/head.txt)" = "$GITHUB_SHA"
    test "$(cat prep/head.txt)" = "$GITHUB_SHA"
    chmod +x solver/bin/*
    cp solver/{programs.stdout,checker-head.stdout,cadical-version.stdout} evidence/
fi
args=(python -B 07-EXTREMAL/results/issue16-one-cap14/spectra.py "$@")
printf '%q ' "${args[@]}" > evidence/check.command.txt
rc=0
"${args[@]}" > evidence/check.stdout 2> evidence/check.stderr || rc=$?
echo "$rc" > evidence/check.exit.txt
cat evidence/check.stderr >&2
if [[ $rc == 0 && $1 == solve ]]; then mkdir brief; cp evidence/{head.txt,check.exit.txt,decisions.json} brief/; fi
exit "$rc"
