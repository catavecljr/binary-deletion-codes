#!/usr/bin/env bash
set -eu
dir=07-EXTREMAL/results/issue16-four-middle
small=07-EXTREMAL/results/issue16-four-small
mkdir -p evidence
git rev-parse HEAD > evidence/head.txt
test "$(cat evidence/head.txt)" = "$GITHUB_SHA"
{ python --version; g++ --version; uname -a; } > evidence/versions.txt
trap '(cd evidence && find . -type f ! -path ./SHA256SUMS -print0 | sort -z | xargs -0 sha256sum > SHA256SUMS)' EXIT
record() {
    local name=$1 rc=0
    shift
    printf '%q ' "$@" > "evidence/$name.command.txt"
    printf '\n' >> "evidence/$name.command.txt"
    "$@" > "evidence/$name.stdout" 2> "evidence/$name.stderr" || rc=$?
    echo "$rc" > "evidence/$name.exit.txt"
    cat "evidence/$name.stderr" >&2
    return "$rc"
}
checked() {
    local source=$1
    (cd "$source" && sha256sum --quiet -c SHA256SUMS)
    test "$(cat "$source/head.txt")" = "$GITHUB_SHA"
}
case "$1" in
prepare)
    record bounds python -B "$dir/bound_certificates.py" --output evidence/bounds.json
    record old python -B "$dir/frontier_inputs.py" 07-EXTREMAL/results/issue16-small-triples evidence/old.txt evidence/old.jsonl
    record aggregate python -B "$dir/aggregate_types.py" --output evidence/q12.txt
    test "$(wc -l < evidence/q12.txt)" -eq 4564
    record aggregate14 python -B "$dir/aggregate_types.py" --q 14 --n 41 --output evidence/q14.txt
    test "$(wc -l < evidence/q14.txt)" -eq 493
    record aggregate17 python -B "$dir/aggregate_types.py" --q 17 --n 48 --output evidence/q17.txt
    test "$(wc -l < evidence/q17.txt)" -eq 863
    record lift-build g++ -std=c++17 -O2 -Wall -Wextra "$dir/join_fast.cpp" -o evidence/join
    record independent-build g++ -std=c++17 -O2 -Wall -Wextra "$dir/lift_faces.cpp" -o evidence/direct
    record orient-build g++ -std=c++17 -O2 -Wall -Wextra "$dir/orient_types.cpp" -o evidence/orient
    record heuristic-build g++ -std=c++17 -O3 -Wall -Wextra "$small/seek_four.cpp" -o evidence/extend
    ;;
lift|orient|extend)
    checked prep
    chmod +x prep/join prep/direct prep/orient prep/extend
    if [[ $1 == lift ]]; then
        rc=0; record enumerate prep/join "$Q" "$N" prep/old.txt 540 || rc=$?
        if [[ $rc == 3 ]]; then grep -q 'time budget: incomplete' evidence/enumerate.stderr; else test "$rc" -eq 0; fi
        if [[ $Q == 8 && $N == 26 ]]; then
            record cross-check prep/direct 8 26 prep/old.txt 180
            record same cmp evidence/cross-check.stdout evidence/enumerate.stdout
            test ! -s evidence/enumerate.stdout
        fi
    elif [[ $1 == orient ]]; then
        rc=0; record enumerate prep/orient 12 36 prep/old.txt prep/q12.txt "$PART" 12 600 || rc=$?
        if [[ $rc == 3 ]]; then grep -q 'time budget: incomplete' evidence/enumerate.stderr; else test "$rc" -eq 0; fi
        rc=0; record fourteen prep/orient 14 41 prep/old.txt prep/q14.txt "$PART" 12 180 || rc=$?
        if [[ $rc == 3 ]]; then grep -q 'time budget: incomplete' evidence/fourteen.stderr; else test "$rc" -eq 0; fi
        rc=0; record seventeen prep/orient 17 48 prep/old.txt prep/q17.txt "$PART" 12 180 || rc=$?
        if [[ $rc == 3 ]]; then grep -q 'time budget: incomplete' evidence/seventeen.stderr; else test "$rc" -eq 0; fi
    else
        record extend python -B "$dir/explore.py" extend "$Q" prep/extend
    fi
    ;;
probe|orders|cover|five)
    checked solver
    chmod +x solver/bin/*
    cp solver/{checker-head.stdout,programs.stdout,cadical-version.stdout} evidence/
    if [[ $1 == five ]]; then
        checked cuts
        record solve python -B "$dir/explore.py" five "$PART"
        record seven-shared python -B "$dir/explore.py" seven-shared "$PART"
    elif [[ $1 == cover ]]; then
        for sub in inputs/*; do checked "$sub"; done
        record solve python -B "$dir/cover.py" "$PART"
    elif [[ $1 == orders ]]; then
        for sub in inputs/*; do checked "$sub"; done
        record solve python -B "$dir/explore.py" orders "$PART"
    elif [[ $PART == 3 ]]; then
        record solve python -B "$dir/explore.py" counts
    else
        record solve python -B "$dir/explore.py" face "$PART"
    fi
    cat evidence/solve.stdout
    ;;
*) exit 2;;
esac
