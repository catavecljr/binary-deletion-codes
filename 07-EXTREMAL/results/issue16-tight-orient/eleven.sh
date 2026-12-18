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
    tail -3 "evidence/$tag.stderr" >&2
    return "$rc"
}
common=${COMMON_COUNT:-11}
[[ "$common" = 10 || "$common" = 11 ]]
dir=07-EXTREMAL/results
prev="$dir/issue16-four-remaining"
here="$dir/issue16-tight-orient"
if [[ "$1" = plan ]]; then
    record types python -B "$prev/high_ceiling.py" "$dir" 14 40 "$common" evidence/types.txt
    cat evidence/types.stdout
    test -s evidence/types.txt
    record compile g++ -std=c++17 -O3 "$here/tight.cpp" -o evidence/orient
    record source sha256sum "$here/tight.cpp" "$prev/extension-cores.txt" evidence/types.txt
else
    (cd prep && sha256sum --quiet -c SHA256SUMS)
    test "$(cat prep/head.txt)" = "$GITHUB_SHA"
    if [[ "$1" = part ]]; then
        chmod +x prep/orient
        rc=0
        record search prep/orient 14 40 "$prev/extension-cores.txt" prep/types.txt "$2" 96 2900 || rc=$?
        if [[ "$rc" = 3 ]]; then grep -q 'time budget: incomplete' evidence/search.stderr; else test "$rc" = 0; fi
        record verify python -B "$here/eleven.py" "$2"
        mkdir brief
        cp evidence/{part.json,verify.exit.txt,head.txt} brief/
    else
        record collect python -B "$here/eleven.py" total
        cat evidence/collect.stdout
    fi
fi
