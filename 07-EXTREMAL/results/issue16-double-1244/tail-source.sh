#!/usr/bin/env bash
set -eu
mkdir evidence
git rev-parse HEAD > evidence/head.txt
test "$(cat evidence/head.txt)" = "$GITHUB_SHA"
{ python -V; gh --version; uname -a; } > evidence/versions.txt
echo 'python -B 07-EXTREMAL/results/issue16-double-1244/tail_source.py' > evidence/source.command.txt
rc=0
python -B 07-EXTREMAL/results/issue16-double-1244/tail_source.py > evidence/source.stdout 2>evidence/source.stderr || rc=$?
echo "$rc" > evidence/source.exit.txt
(cd evidence && find . -type f ! -path ./SHA256SUMS -print0 | sort -z | xargs -0 sha256sum > SHA256SUMS)
exit "$rc"
