#!/usr/bin/env bash
set -eu
folder=07-EXTREMAL/results/issue16-seven-padding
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

{ g++ --version; gh --version; } >> evidence/versions.txt
record archive gh api repos/catavecljr/binary-deletion-codes/actions/artifacts/16005956296/zip
mv evidence/archive.stdout source.zip
record archive_digest sha256sum source.zip
record input python -B "$folder/read.py" source
record build g++ -O3 -std=c++17 -Wall -Wextra -pedantic "$folder/sieve.cpp" -o sieve
record executable sha256sum sieve
record sieve ./sieve evidence/witnesses.bin < tables.txt
record verify python -B "$folder/read.py" verify
