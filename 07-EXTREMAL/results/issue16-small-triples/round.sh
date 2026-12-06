#!/usr/bin/env bash
set -eu
dir=07-EXTREMAL/results/issue16-small-triples
prior=07-EXTREMAL/results/issue16-three
mkdir -p evidence
git rev-parse HEAD > evidence/head.txt
test "$(cat evidence/head.txt)" = "${GITHUB_SHA:-$(git rev-parse HEAD)}"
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
case "$1" in
prepare)
    record witnesses python -B "$dir/witnesses.py"
    record independent node "$dir/word_audit.mjs" --jsonl evidence/witnesses.stdout
    record spectra python -B "$dir/equality.py" "$prior" "$dir/evidence/pr20.zip" --out evidence/spectra
    record targets cmp evidence/spectra/unknown-q10.txt "$dir/q10-targets.txt"
    cat evidence/spectra.stdout
    ;;
catalogue)
    mkdir -p evidence/cuts
    record build g++ -std=c++17 -O3 -Wall -Wextra "$prior/cut_catalog.cpp" -o /tmp/bd-small-cuts
    for kind in 441 442 443 444; do
        record "rank-$kind" /tmp/bd-small-cuts "$kind" 0 "evidence/cuts/$kind.tsv" --all
    done
    ;;
ten)
    (cd cuts && sha256sum --quiet -c SHA256SUMS)
    (cd solver && sha256sum --quiet -c SHA256SUMS)
    test "$(cat cuts/head.txt)" = "$GITHUB_SHA"
    test "$(cat solver/head.txt)" = "$GITHUB_SHA"
    chmod +x solver/bin/*
    cp solver/{programs.stdout,cadical-version.stdout,checker-head.stdout} evidence/
    record decide python -B "$dir/solve_ten.py" "$PART" cuts/cuts solver/bin evidence/case
    cat evidence/decide.stdout
    ;;
short)
    case "$Q" in
    3) lengths=(11);;
    4) lengths=(15 14);;
    5) lengths=(18 17);;
    7) lengths=(23);;
    *) exit 2;;
    esac
    record classify python -B "$dir/short_profiles.py" "$Q" "${lengths[@]}" --out evidence/profiles
    cat evidence/classify.stdout
    ;;
probe)
    (cd cuts && sha256sum --quiet -c SHA256SUMS)
    (cd solver && sha256sum --quiet -c SHA256SUMS)
    test "$(cat cuts/head.txt)" = "$GITHUB_SHA"
    test "$(cat solver/head.txt)" = "$GITHUB_SHA"
    chmod +x solver/bin/*
    cp solver/{programs.stdout,cadical-version.stdout,checker-head.stdout} evidence/
    record decide python -B "$dir/probe.py" "$FAMILY" "$PART" cuts/cuts solver/bin evidence/case
    cat evidence/decide.stdout
    ;;
combine)
    record audit python -B "$dir/combine.py" "$GITHUB_SHA" stage verified
    cat evidence/audit.stdout
    ;;
remaining)
    (cd solver && sha256sum --quiet -c SHA256SUMS)
    test "$(cat solver/head.txt)" = "$GITHUB_SHA"
    chmod +x solver/bin/*
    cp solver/{programs.stdout,cadical-version.stdout,checker-head.stdout} evidence/
    record solve python -B "$dir/remaining.py" shard --head "$GITHUB_SHA" --part "$PART" --inputs profiles --binaries solver/bin --out evidence/raw
    cat evidence/solve.stdout
    ;;
classify)
    record independent-orbits python -B "$dir/check_hosted_profiles.py" profiles "$dir/evidence/pr20.zip" "$prior/evidence/pr18.zip" --head "$GITHUB_SHA"
    record classify python -B "$dir/remaining.py" combine --head "$GITHUB_SHA" --inputs profiles --shards shards --out evidence
    cat evidence/classify.stdout
    ;;
*) exit 2;;
esac
