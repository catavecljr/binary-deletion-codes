#!/usr/bin/env bash
set -eu
dir=07-EXTREMAL/results/issue16-four-coupled
mid=07-EXTREMAL/results/issue16-four-middle
mkdir -p evidence
git rev-parse HEAD > evidence/head.txt
test "$(cat evidence/head.txt)" = "$GITHUB_SHA"
{ python --version; g++ --version; uname -a; } > evidence/versions.txt
trap '(cd evidence && find . -type f ! -path ./SHA256SUMS -print0 | sort -z | xargs -0 sha256sum > SHA256SUMS)' EXIT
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
check() {
    (cd "$1" && sha256sum --quiet -c SHA256SUMS)
    test "$(cat "$1/head.txt")" = "$GITHUB_SHA"
}
case "$1" in
prepare)
    record prior python -B "$mid/frontier_inputs.py" 07-EXTREMAL/results/issue16-small-triples evidence/old.txt evidence/old.jsonl
    record sources python -B "$dir/sources.py" archives evidence/old.txt evidence/cores.txt
    record compile g++ -std=c++17 -O2 -Wall -Wextra "$mid/orient_types.cpp" -o evidence/orient
    record fixed-build g++ -std=c++17 -O3 -Wall -Wextra "$dir/extend_three.cpp" -o evidence/extend
    record fixed-check python -B "$dir/anchors.py" evidence/extend
    ;;
frequencies)
    record sorted python -B "$mid/aggregate_types.py" --q "$Q" --n "$N" --output evidence/histograms.txt
    ;;
orient)
    check prep; check freq
    chmod +x prep/orient
    rc=0; record orientations prep/orient "$Q" "$N" prep/cores.txt freq/histograms.txt "$PART" 12 700 || rc=$?
    if [[ $rc == 3 ]]; then grep -q 'time budget: incomplete' evidence/orientations.stderr; else test "$rc" -eq 0; fi
    ;;
queries)
    check solver
    chmod +x solver/bin/*
    cp solver/{checker-head.stdout,programs.stdout,cadical-version.stdout} evidence/
    record decisions python -B "$dir/queries.py" "$PART"
    ;;
anchors)
    check prep
    chmod +x prep/extend
    record fixed python -B "$dir/anchors.py" prep/extend "$Q" "$N"
    ;;
*) exit 2;;
esac
