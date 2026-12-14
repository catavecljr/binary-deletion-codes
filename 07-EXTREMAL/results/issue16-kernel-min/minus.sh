#!/usr/bin/env bash
set -eu
mkdir evidence
git rev-parse HEAD > evidence/head.txt
test "$(cat evidence/head.txt)" = "$GITHUB_SHA"
trap '(cd evidence && find . -type f ! -path ./SHA256SUMS -print0 | sort -z | xargs -0 sha256sum > SHA256SUMS)' EXIT
(cd solver && sha256sum --quiet -c SHA256SUMS)
chmod +x solver/bin/*
cp solver/{programs.stdout,cadical-version.stdout,checker-head.stdout} evidence/
python -V > evidence/python-version.txt
echo 'python -B 07-EXTREMAL/results/issue16-kernel-min/minus.py' > evidence/test.command.txt
rc=0
python -B 07-EXTREMAL/results/issue16-kernel-min/minus.py > evidence/test.stdout 2>evidence/test.stderr || rc=$?
echo "$rc" > evidence/test.exit.txt
cat evidence/test.stdout
cat evidence/test.stderr >&2
exit "$rc"
