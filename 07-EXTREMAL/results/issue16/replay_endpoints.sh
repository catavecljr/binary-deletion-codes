#!/usr/bin/env bash
# From the repository root. The hosted workflow starts with a clean checkout.
set -eu
dir=07-EXTREMAL/results/issue16
mkdir evidence
git rev-parse HEAD > evidence/head.txt
test "$(cat evidence/head.txt)" = "${GITHUB_SHA:-$(git rev-parse HEAD)}"
{ python --version; g++ --version; uname -a; } > evidence/versions.txt
trap '(cd evidence && sha256sum -- *.txt *.stdout *.stderr > SHA256SUMS)' EXIT

record() {
    local label=$1 rc=0
    shift
    printf '%q ' "$@" > "evidence/$label.command.txt"
    printf '\n' >> "evidence/$label.command.txt"
    "$@" > "evidence/$label.stdout" 2> "evidence/$label.stderr" || rc=$?
    echo "$rc" > "evidence/$label.exit.txt"
    cat "evidence/$label.stderr" >&2
    return "$rc"
}

record seed python -B "$dir/check_endpoints.py"
record profiles python -B "$dir/endpoint_profiles.py" --profiles-out evidence/q6.txt
record compile g++ -std=c++17 -O3 -Wall -Wextra -pedantic "$dir/endpoint_search.cpp" -o /tmp/issue16-endpoint-search
record search bash -c 'exec /tmp/issue16-endpoint-search 1000000000 < evidence/q6.txt'
record check python -B "$dir/check_endpoints.py" --ledger evidence/q6.txt evidence/search.stdout --cores-out evidence/cores.txt
record plain bash -c 'exec /tmp/issue16-endpoint-search --plain 0 < evidence/cores.txt'
record audit python -B "$dir/check_endpoints.py" --plain-ledger evidence/cores.txt evidence/plain.stdout
cat evidence/check.stdout
tail -1 evidence/audit.stdout
