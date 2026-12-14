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
for h in "$1"; do
    record "ceiling-$h" python -B "$prev/high_ceiling.py" "$dir" 14 40 "$h" "evidence/types-$h.txt"
    cat "evidence/ceiling-$h.stdout"
done
if [[ "$1" = 14 ]]; then test ! -s evidence/types-14.txt; exit 0; fi
record compile g++ -std=c++17 -O3 "$dir/issue16-four-middle/orient_types.cpp" -o orient
record dependencies sha256sum "$prev/extension-cores.txt" "$prev/high_ceiling.py" "$dir/issue16-four-small/q16_reduction.py" "$dir/issue16-four-middle/"{orient_types,lift_faces}.cpp
for h in "$1"; do
    if [[ ! -s "evidence/types-$h.txt" ]]; then continue; fi
    rc=0
    record "orient-$h" ./orient 14 40 "$prev/extension-cores.txt" "evidence/types-$h.txt" 0 1 510 || rc=$?
    if [[ "$rc" == 3 ]] && grep -q 'local time budget: incomplete' "evidence/orient-$h.stderr"; then
        echo "INCOMPLETE" > "evidence/status-$h.txt"
    else
        test "$rc" = 0
        grep -q 'final_orbits=' "evidence/orient-$h.stderr"
        echo "ENUMERATED" > "evidence/status-$h.txt"
    fi
    wc -l "evidence/orient-$h.stdout"
done
