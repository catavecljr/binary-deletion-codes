#!/usr/bin/env bash
set -eu
mkdir evidence
git rev-parse HEAD > evidence/head.txt
test "$(cat evidence/head.txt)" = "$GITHUB_SHA"
{ python -V; g++ --version; uname -a; } > evidence/versions.txt
trap '(cd evidence && find . -type f ! -path ./SHA256SUMS -print0 | sort -z | xargs -0 sha256sum > SHA256SUMS)' EXIT
record() {
    local tag=$1 rc=0
    shift
    printf '%q ' "$@" > "evidence/$tag.command.txt"
    "$@" > "evidence/$tag.stdout" 2> "evidence/$tag.stderr" || rc=$?
    echo "$rc" > "evidence/$tag.exit.txt"
    cat "evidence/$tag.stderr" >&2
    return "$rc"
}
dir=07-EXTREMAL/results
prev="$dir/issue16-four-remaining"
here="$dir/issue16-tight-orient"
record compile g++ -std=c++17 -O3 "$here/tight.cpp" -o orient
record source sha256sum "$here/tight.cpp" "$prev/extension-cores.txt" "$here/types-$1.txt"
record search ./orient 14 40 "$prev/extension-cores.txt" "$here/types-$1.txt" "$2" "$3" 2400
grep -q final_orbits= evidence/search.stderr
tail -1 evidence/search.stderr
